Usual Work Shell
---

This is a collection for me to deal with my usual work.

#### INSTALLATION
+ Just do this: **sh ./setup.sh** (May need root auth password)

#### SHELL LIST

1. [checkWork.sh](./scripts/checkWork.sh) check your daily coding work in a git project.
2. [topNCoder.sh](./scripts/topNCoder.sh) find out who take the most commits.
3. [allCode.sh](./scripts/allCode.sh) get all your project code into a file with file extension filter.
4. [phpmcf.sh](./scripts/phpmcf.sh) format your whole php project code with just on line command.
5. [rmFilesByExtension.sh](./scripts/rmFilesByExtension.sh) remove files by specific extension name in current folder.

#### DEVELOPMENT

Run the offline installer regression tests from the repository root:

```sh
python3 -B -m unittest discover -s tests -v
bash -n setup.sh
shellcheck setup.sh
```

The tests use temporary fixtures and fake commands; they do not call real `sudo` or install files. The installer now returns the failed permission/copy command's exit status and prints success only after both commands succeed. It does not roll back a partial copy.

GitHub Actions runs these four tests and both shell checks on pushes, pull requests, and manual dispatch with Ubuntu and Python 3.12. It uses read-only repository permissions and the runner's ShellCheck, with no dependency installation or real privileged installation.

See [CLAUDE.md](CLAUDE.md) for the utility layout, focused checks, and side-effect boundaries.

#### LICENSE
See [LICENSE](./LICENSE)

