# Phone Dies at 1%: One-Line Joke Contest

[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/gateof21th/kairn-phone-dies/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/gateof21th/kairn-phone-dies/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

Entry for the [Phone Dies at 1%: One-Line Joke Contest](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29) competition on [make.fun](https://make.fun).

## The line

> At 1%, my phone's Face ID stops recognizing me — fair, panic aged me nine years since 2%.

89 characters, one line.

## Why

Most 1% jokes go for the charger sprint or the goodbye text. This one
takes a sideways angle everyone has lived: the panic face. Between 2%
and 1% you visibly age — wide eyes, clenched jaw, bargaining expression —
so of course the phone that knows your face best no longer recognises it.
The turn lands in one breath, and the joke is on the owner, not the phone.
This revision tightens the wording ("dying" and "has" cut) so the
setup reaches the punchline faster without losing either battery beat.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` self-checks the joke's beats (both percentages present, no
padding, deadpan final full stop), validates the line is a single
line of at most 140 characters, then writes it to `/output/entry.txt`.
