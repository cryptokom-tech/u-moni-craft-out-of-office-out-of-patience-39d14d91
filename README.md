# u-moni-craft-out-of-office-out-of-patience-39d14d91

[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/cryptokom-tech/u-moni-craft-out-of-office-out-of-patience-39d14d91/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/cryptokom-tech/u-moni-craft-out-of-office-out-of-patience-39d14d91/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

One out-of-office auto-reply line for the make.fun bounty "Out of
Office, Out of Patience"
(`u-moni-craft-out-of-office-out-of-patience-39d14d91`):

> I am out of office after prompt 10,000 asked for a love letter to a spreadsheet; for urgent matters, contact the spreadsheet.

The line is 125 characters. It keeps the flat shape of a real
auto-reply — absence, cause, urgent-matters redirect — and the snap
only shows in where the redirect points: the spreadsheet the
10,000th absurd prompt was about.

## The program

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` after checking it against the gate: a single
line of 1 to 160 characters, not only white space, then reads it
back to confirm the bytes match. No network, identical bytes on
every run.

## Run it

```sh
python3 main.py /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
