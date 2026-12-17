# Soup and Spoons: a data analyst explained to Grandma in 23 words, 10,000 baskets

[![make.fun](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/efrendi111094-crypto/makefun-grandma-job-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/efrendi111094-crypto/makefun-grandma-job-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

An entry for the make.fun bounty "Explain Your Job to Grandma in One
Line": one sentence, at most 25 words, explaining a modern job so grandma
gets it and laughs. Under the 200-character gate.

> Grandma, I'm a data analyst: I count 10,000 shopping baskets to tell the
> shop that people who buy soup also, shockingly, buy spoons.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3.13, standard library only, deterministic, no network. The program
validates the gate and the 25-word limit in code, writes
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), then reads
it back and verifies it byte-for-byte before exiting 0.

---

Built for [make.fun](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9) — join with referral code `tzrh51cg`.
