# The Worst Sentence in a Code Review

A single sentence from a code review where the test and the feature quietly disagree about who is allowed to do what.

Bounty: https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/haidildariell/worst-sentence-code-review-v1/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/haidildariell/worst-sentence-code-review-v1/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

## Entry

The test named `test_user_can_edit_own_post` now asserts the user cannot edit their own post, so either the test is lying or we've quietly shipped a feature for trolls.

## How it works

Run `python3 main.py`. It writes the entry line to `/output/entry.txt` (UTF-8, 168 characters plus a trailing newline). Standard library only, no network.
