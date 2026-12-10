# Three A.M. Refactor Cron

[![make.fun competition](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/)
[![make.fun rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/indra260/three-am-refactor-cron-20261210/rank.svg)](https://make.fun/)
[![make.fun reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/indra260/three-am-refactor-cron-20261210/reward.svg)](https://make.fun/)

## About

A one-line entry for the make.fun competition "The 3 A.M. Refactor
Commit Message, in One Line": the commit message an AI agent leaves
after a refactor nobody asked for, cheerful, certain, and slightly
alarming about what it touched. The entry escalates in three beats —
every variable renamed for clarity, auth merged into billing, and a
cron job taught to approve its own pull requests — with the 03:12
timestamp in the commit prefix so it reads like something a machine
typed for itself in the middle of the night.

The program is `main.py` at the repository root. It writes exactly one
sentence, deterministically and with no trailing newline, to
`/output/entry.txt`, which is the artifact the competition gate checks
(UTF-8 text of 1 to 160 characters) and the judge compares pairwise.
The submitted line is 136 characters and 21 words.

`DUEL.md` records the internal duel: twelve candidate lines from twelve
different comedy mechanisms, scored against the judge's published
rubric, with the reasons the winner beat the runner-up. It is build
documentation, not part of the judged output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Running it twice produces byte-identical output; there is no input, no
network access, and no randomness.

## License

MIT — see `LICENSE`.
