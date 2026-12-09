#!/usr/bin/env python
"""Publish the HTML of 機械学習帳 to GitHub Pages.

Build the book with tools/build.py first, then run:

    python tools/upload.py

This commits the files in _build/html to the gh-pages branch (replacing its
contents) and force-pushes the branch to origin, in the same way as
`ghp-import -n -p -f _build/html`. It works on Windows, macOS and Linux;
only git and the ghp-import package are needed.

Use --no-push to update the local gh-pages branch without pushing it.
"""
import argparse
import os
import pathlib
import subprocess
import sys

try:
    from ghp_import import GhpError, ghp_import
except ImportError:
    sys.exit('ghp-import is not installed (pip install ghp-import).')

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUTDIR = ROOT / '_build' / 'html'
BRANCH = 'gh-pages'
REMOTE = 'origin'


def source_commit():
    """Return the short hash of the commit the book was built from."""
    try:
        out = subprocess.run(
            ['git', 'rev-parse', '--short', 'HEAD'],
            cwd=ROOT, capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument(
        '--no-push', action='store_true',
        help=f'update the local {BRANCH} branch only (do not push)')
    args = parser.parse_args()

    # The redirect pages are written by tools/build.py; their absence means
    # that the HTML was not built by it (e.g., without BASE_URL=/mlnote).
    for name in ('index.html', 'regression/01sra.html'):
        if not (OUTDIR / name).is_file():
            sys.exit(f'{OUTDIR / name} not found: run "python tools/build.py" first.')

    commit = source_commit()
    message = f'Update the book (built from {commit})' if commit else 'Update the book'

    # ghp-import runs git in the current directory.
    os.chdir(ROOT)
    try:
        ghp_import(
            str(OUTDIR),
            mesg=message,
            nojekyll=True,          # serve files and folders starting with "_"
            push=not args.no_push,
            force=True,
            remote=REMOTE,
            branch=BRANCH,
        )
    except GhpError as e:
        sys.exit(f'ghp-import failed: {e.message}')
    except subprocess.CalledProcessError as e:
        sys.exit(f'git failed: {e}')

    if args.no_push:
        print(f'Updated the local {BRANCH} branch (not pushed).')
    else:
        print(f'Pushed {OUTDIR.relative_to(ROOT).as_posix()} to {REMOTE}/{BRANCH}.')


if __name__ == '__main__':
    main()
