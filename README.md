# guildmas-backlog

A tiny command-line gift-list helper, used as a small backlog item for Factory's
[12 Days of Guildmas](https://factory.com/guildmas) Stop I
("Don't Bring Your Backlog Home for Christmas").

## Usage

```bash
python3 giftlist.py gifts.txt
```

## Gift list format

One gift per line. Lines starting with `#` are comments, and blank lines are
just spacing. Comments and blank lines are skipped when the list is loaded.

## Tests

```bash
python3 -m unittest -v
```
