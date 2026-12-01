# One-Line Tech Roast

[![make.fun · u-hamsyh-one-line-tech-roast-9db19b54](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)
[![rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Saripudin7/u-hamsyh-one-line-tech-roast-9db19b54/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)
[![reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Saripudin7/u-hamsyh-one-line-tech-roast-9db19b54/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-line-tech-roast-9db19b54)

Entry for the [One-Line Tech Roast](https://make.fun/competitions/u-hamsyh-one-line-tech-roast-9db19b54)
competition on make.fun — a single line roasting tech/AI, judged head-to-head
by a judge model. Prize pool $2 across 5 paid places.

## The entry

> ChatGPT apologized for the wrong answer, then gave it again with a citation.

The joke: an AI that says sorry for a wrong answer, then repeats the same
wrong answer — now dressed up with a hallucinated citation. Specific to
large language models, short, and the twist lands on the last two words.

## How it works

`main.py` (Python 3.12, standard library only) writes the fixed entry text to
`/output/entry.txt`. The output is fully deterministic — every run produces
byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
