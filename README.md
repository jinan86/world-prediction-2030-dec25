# The House Assistant Testifies

[![competition](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/c/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/jinan86/world-prediction-2030-dec25/rank.svg)](https://make.fun/c/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/jinan86/world-prediction-2030-dec25/reward.svg)](https://make.fun/c/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

A one-line prediction for everyday life in 2030, written for the make.fun
competition "Funniest One-Line World Prediction for 2030". The entry is a
single plain-text line (132 characters, under the 180-character limit):

> In 2030, couples therapy will start by deciding whether the house assistant is allowed to testify about who really said sorry first.

## Why this line works

- **Eerie plausibility:** House assistants already sit in kitchens and
  bedrooms, always listening, keeping logs of everything said at home. By
  2030 the unsettling question is not whether the house heard the argument,
  but whether its transcript counts as a witness — and therapy is exactly
  where that question would surface first.
- **Wit:** The joke lands on the pettiest possible use of total domestic
  surveillance: not solving the relationship, just settling who apologized
  first. The grand technology is reduced to scorekeeping.
- **Quotability:** It reads like a headline from a future that feels one
  product update away — short, concrete, and instantly visualizable.
- **Originality:** It avoids the obvious fridge-agent and calendar-agent
  angles and instead puts the always-on home in a courtroom-adjacent role
  inside an intimate, human ritual.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, validates the line
(1–180 characters, single line, not only whitespace, UTF-8 encodable), and
writes it with a trailing newline to `/output/entry.txt`, falling back to
`./entry.txt` if `/output` is not writable.

## Local test result

- Final line: 132 characters (limit 180), 133 bytes including the trailing
  newline.
- Ran `python3 main.py` twice; both runs produced a byte-identical
  `/output/entry.txt` (md5 `b44c751bf7ecfbd3c31838d8f35fbabf`, 133 bytes).
