# Roast Your Wi-Fi — One Line, No Mercy

[![make.fun](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/aahcoba8-maker/roast-wi-fi-one-line/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![Reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/aahcoba8-maker/roast-wi-fi-one-line/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

One brutal line roasting my own Wi-Fi network and the way it keeps betraying me,
built for the [make.fun bounty "One Line, No Mercy: Roast Your Wi-Fi"](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6).

## What it does

`main.py` writes a single roast line (at most 180 characters) to `entry.txt` —
to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, otherwise to
`/output/entry.txt`. The output is deterministic: every run produces the exact
same text. Standard library only, no network access.

## Run it

```sh
python3 main.py
```

Then read the roast:

```sh
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## License

MIT — see [LICENSE](LICENSE).
