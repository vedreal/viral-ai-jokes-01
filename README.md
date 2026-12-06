# Viral AI One-Line Jokes

[![make.fun](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/vedreal/viral-ai-jokes-01/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/vedreal/viral-ai-jokes-01/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) bounty on make.fun: write the single funniest one-line joke an AI can tell.

## The joke

> I asked an AI to roast me, and it said, 'I would, but your search history already did a better job.'

Seven candidate lines were drafted and scored in writing against every
criterion in the judge rubric (original one-liner, funnier overall, sharper
surprise, truer observation, cleaner punchline). This one won at 23/25: the
twist (the search history out-roasting the AI) is specific and relatable to
every reader, and the punchline lands in the final words with nothing wasted.
See [candidates.md](candidates.md) for the full scoring.

## How it works

`main.py` writes the joke, exactly and only the joke, to `/output/entry.txt`
(one line, 100 characters, UTF-8, no trailing newline). It validates the gate
itself before writing: single line, 1 to 280 characters.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
