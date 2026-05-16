# D90 Reflection — The Most Dangerous Writing App

## Approach
Framed it as a tiny product, not a tutorial: who's the user (a stuck writer), what's the *one* mechanic (idle = wipe), and what's the minimum UI to make that mechanic *feel* threatening. Chose Tkinter — native desktop, no Electron tax, consistent with the 100 Days course's desktop track. Built it as a single `tk.Tk` subclass so state lives in one place.

The architecture is three pieces:
1. A `<Key>` binding stamps `last_keystroke` on every press.
2. A `_tick()` loop polls every 100 ms, compares now vs. last keystroke, updates a progress bar.
3. Once idle ≥ 5s → `_wipe()` deletes the buffer.

Added two product touches on top of the bare spec: a panic-red background once you cross 60% of the idle window (loss aversion made visceral), and a word-goal "win condition" that saves `session.txt` — turning a punishment app into a completion loop.

## What was easy
- The core mechanic. Tkinter's `after()` + a timestamp diff is maybe 15 lines of real logic.
- Wiring `<Key>` to reset the timer — that's the whole product in one binding.

## What was hard
- **Avoiding feature creep.** First instinct was a pause button, a save-draft, a difficulty selector. All of those *kill the product*. The whole point is no escape valve. Cutting features was harder than writing them.
- **Making the threat feel real.** A silent countdown doesn't apply pressure. The red background + shrinking progress bar do. UX, not engineering.
- **Edge case: should the timer run before the first keystroke?** Decided no — you only enter the danger zone once you've started. Otherwise opening the app would wipe your nothing, which is annoying without being interesting.

## Biggest learning
Product constraints can be *the feature*. Most apps add features to feel valuable; this one strips them to feel valuable. The "you can't save, you can't pause, you can't undo" list is longer than the feature list, and that's why it works. Carries over to liveops: sometimes the right move is to remove an option, not add one (e.g., timed sales that *can't* be extended drive more urgency than "limited-time" ones that can).

## What I'd do differently next time
- Ship a packaged binary (PyInstaller) so it's truly a double-clickable desktop app, not "run Python." That's the difference between a project and a product.
- Add session telemetry (idle events, words/min, wipes per session) — even local-only. You can't tune the difficulty curve without data.
- A/B the idle threshold (5s vs 7s vs adaptive) — this is exactly the kind of mechanic where the "obvious" default is probably wrong.
- Filing this reflection in Obsidian under `Projects/100 Days Programming/D90` with wiki-links to earlier Tkinter days (D29 password manager, D31 flash cards) — pattern recognition across the course is where the real compounding happens.
