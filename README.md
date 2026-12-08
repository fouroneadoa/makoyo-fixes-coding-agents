[![One Sentence That Fixes Coding Agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/fouroneadoa/makoyo-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/fouroneadoa/makoyo-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

A tiny program that writes one system-prompt line for AI coding agents
(142 characters) to `entry.txt`, targeting the over-engineering failure
mode: agents that keep adding files, abstractions and features after the
work is already green.

> Ship the smallest change that turns the 1 failing test green, then stop; every file you touch after green is a regression you volunteered for.

## How it works

`main.py` (standard library only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `$OUT_DIR`), after
validating it against the gate: 1–200 characters, not blank, valid UTF-8.
The output is deterministic — the same 142 bytes on every run.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Built for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
"One Sentence That Fixes Coding Agents".
