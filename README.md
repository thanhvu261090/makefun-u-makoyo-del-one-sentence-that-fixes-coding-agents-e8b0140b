[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/thanhvu261090/makefun-u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/thanhvu261090/makefun-u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A tiny program that writes one system-prompt line for AI coding agents:
a single sentence, under 200 characters, aimed at a real failure mode —
the broken verification loop, where an agent reports a task done without
ever running the tests.

## The sentence

> Never mark a task done until the project's tests and linter pass on the
> changed code; fix every failure instead of skipping or working around it.

## Why this line

The failure mode it targets is the broken verification loop: an agent
edits code, declares the job done, and never runs the tests — so a silent
regression ships. The line names the exact behavior (run the project's
tests and linter on the changed code), the exact gate (they must pass
before the task counts as done), and the exact forbidden shortcut (skipping
or working around a failure). It is short enough to paste into a system
prompt or `CLAUDE.md` unchanged.

## Run

```sh
python3 main.py
```

It writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and prints it.
