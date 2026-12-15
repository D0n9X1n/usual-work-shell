# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Structure and side effects

This is a collection of Bash utilities, not one application. Top-level scripts under `scripts/` report Git activity, collect source files, format PHP, create project files, or delete files by extension. Shared helpers live under `scripts/common/`; `scripts/lib/phpcf/` is a bundled PHP formatter, and `scripts/res/github-template/` contains templates for generated projects, not this repository's contribution policy.

`setup.sh` expects the repository root as the current directory. It makes the top-level shell scripts executable and copies `scripts/*` recursively into `/usr/local/bin/` with `sudo`. It stops on a failed permission or copy command, preserving that command's exit status. It does not roll back a partial copy. Do not run installation or destructive helpers as a validation shortcut.

## Safe checks

There is no build step. Run from the repository root:

```sh
python3 -B -m unittest discover -s tests -v
python3 -B -m unittest discover -s tests -k chmod -v
bash -n setup.sh
shellcheck setup.sh
git diff --check
```

The Python 3 standard-library tests run the real installer entry point under `/bin/bash` and `/bin/sh`, with a sanitized environment and a PATH containing only recording `chmod` and `sudo` stubs. They verify success, both command failures, and a missing command without changing host permissions or installing files. They do not prove a real privileged installation succeeds.

`.github/workflows/ci.yml` runs the four tests, `bash -n setup.sh`, and `shellcheck setup.sh` on pushes, pull requests, and manual dispatch with Ubuntu and Python 3.12. It uses read-only repository permissions and the runner's ShellCheck; it does not install dependencies or run a real privileged installation.

Other helpers may require Git, GNU awk, or PHP and have their own working-directory assumptions. Read the selected script before running it. Do not reformat or upgrade the bundled PHP library for an unrelated shell fix.
