[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/c/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/Fawulana/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9-entry/rank.svg)](https://make.fun/c/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/Fawulana/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9-entry/reward.svg)](https://make.fun/c/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

# Explain Your Job to Grandma in One Line

A tiny, deterministic, offline Python program that writes a single
sentence (at most 25 words) explaining a modern job — training AI to
answer politely — in plain, kitchen-table words a grandma gets at once,
with the laugh in the patient "no, sweetie, try again" refrain repeated
ten thousand times a day.

## Run

```sh
python3 -P -s main.py
```

This writes the sentence to `entry.txt` in the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, or `/output` when that
variable is not set, creating the directory if needed. No network, no
third-party packages — standard library only, and every run writes
byte-identical output.
