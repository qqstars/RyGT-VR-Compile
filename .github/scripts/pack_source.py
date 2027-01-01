"""Pack the complete source of a build (GPL-2.0 section 3) into a .tar.gz.

usage: pack_source.py OUTPUT NAME=REPO... [--changed NAME=REPO] [--file NAME=PATH]...

Names come from `git ls-files -z` as UTF-8, so non-ASCII file names survive on Windows
(tar.exe could not read them from a list file).
"""
import argparse
import os
import subprocess
import sys
import tarfile


def pair(text):
    name, sep, path = text.partition("=")
    if not sep or not name or not path:
        raise argparse.ArgumentTypeError(f"not NAME=PATH: {text}")
    return name, path


def git_names(repo, *args):
    out = subprocess.run(["git", "-C", repo, *args], check=True, stdout=subprocess.PIPE).stdout
    return [name for name in out.decode("utf-8", "surrogateescape").split("\0") if name]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output")
    parser.add_argument("trees", nargs="+", type=pair)
    parser.add_argument("--changed", action="append", default=[], type=pair)
    parser.add_argument("--file", action="append", default=[], type=pair)
    args = parser.parse_args()

    entries = list(args.file)
    for prefix, repo in args.trees:
        entries += [(f"{prefix}/{n}", os.path.join(repo, n))
                    for n in git_names(repo, "ls-files", "-z", "--recurse-submodules")]
    for prefix, repo in args.changed:
        entries += [(f"{prefix}/{n}", os.path.join(repo, n))
                    for n in git_names(repo, "diff", "--name-only", "--ignore-submodules", "-z")]

    count = 0
    with tarfile.open(args.output, "w:gz", compresslevel=6) as archive:
        for name, path in entries:
            if os.path.isdir(path) and not os.path.islink(path):
                continue  # a submodule that was not fetched: not part of this build
            archive.add(path, arcname=name, recursive=False)  # a missing file is an error
            count += 1
    print(f"{args.output}: {count} files, {os.path.getsize(args.output)} bytes")


if __name__ == "__main__":
    sys.exit(main())
