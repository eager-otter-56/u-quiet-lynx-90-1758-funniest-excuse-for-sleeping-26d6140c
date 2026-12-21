[![make.fun · u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/eager-otter-56/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/eager-otter-56/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

# The Cat Authorized It

A one-line excuse for sleeping in, written for the make.fun micro
competition `u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c`
(limit: 140 characters; this entry is 112).

> I didn't hit snooze, the cat rested his cold nose on the screen and accidentally authorized twenty more minutes.

## Usage

```sh
python3 main.py --output <file.txt | directory>
```

- `--output` ending in `.txt` is treated as the output file; otherwise it
  is treated as a directory and `entry.txt` is written inside it.
- Without `--output`, the output goes to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
  falling back to `/output/entry.txt`.
- `--input` is accepted for interface compatibility and ignored.

The entry text is validated against the 140-character limit before writing,
and the output file is written plainly with mode 644.

## License

MIT — see [LICENSE](LICENSE).
