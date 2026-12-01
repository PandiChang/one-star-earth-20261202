[![make.fun competition](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![make.fun rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/PandiChang/one-star-earth-20261202/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/leaderboard)
[![make.fun reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/PandiChang/one-star-earth-20261202/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

# One-Star Reviews of Planet Earth

Entry for the make.fun bounty [One-Star Reviews of Planet Earth](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b).

## Entry

> 1 star. Beautiful planet, terrible tenants: they burn the furniture, poison the minibar ocean, and leave one-star reviews of the only home they have.

中文：1 星。星球很美，租户很烂：他们烧家具、往迷你吧的海洋里下毒，还给自己唯一的家打一星差评。

- Characters: 149 (gate: 1–159)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The review is written like a real hotel review that keeps escalating:
the planet itself gets praised, the tenants get the one star. The
complaints are concrete and visual — furniture burned, the minibar
ocean poisoned — and the last clause turns the review on its own
writers: the tenants are leaving one-star reviews of the only home
they have. The meta twist is the second laugh, saved for the end.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–159 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.
