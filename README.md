# The Most Dangerous Writing App — Day 90

Type continuously. Stop for 5 seconds and **everything you wrote disappears**. No saves, no pause, no undo.

Built for Day 90 of the 100 Days of Code challenge — two flavors:

- `dangerous_writer.py` — native desktop app (Tkinter). Run with `python3 dangerous_writer.py`.
- `index.html` — single-file web version. Open it in any browser.

## Features
- 5-second idle timer; wipe at zero
- Panic-red background once you cross 60% of the idle window
- Word counter + 250-word win condition (saves / downloads `session.txt`)
- "Buy me a coffee" support button → [chenbuilds](https://buymeacoffee.com/chenbuilds?new=1)

## Configure
Edit the constants at the top of either file:
- `IDLE_LIMIT` / `IDLE_LIMIT_MS` — danger window
- `WORD_GOAL` — words required to "survive"

## Reflection
See [`reflection.md`](reflection.md) for the journal entry.
