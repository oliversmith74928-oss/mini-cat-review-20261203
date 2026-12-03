[![make.fun](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![make.fun rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/oliversmith74928-oss/mini-cat-review-20261203/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![make.fun reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/oliversmith74928-oss/mini-cat-review-20261203/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

# One-Star Review, Written by the Cat

Entry for the make.fun bounty
[One-Star Review, Written by the Cat](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91).

`main.py` (Python 3.13, standard library only) writes a single short one-star
review, in the voice of a house cat, of its owner's work-from-home setup, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The review is a fixed,
deterministic string — the same bytes on every run:

> One star. He bought a standing desk, then sat on my sunny spot all day.
> I typed my resignation on his keyboard. Ignored.

120 characters, 23 words — inside the 1–130 character gate and roughly 20
words. The grievance is clear (the owner stole the cat's sunny spot), the
home-office detail is concrete (standing desk, keyboard), and the punchline
lands (the cat's typed resignation was ignored).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
