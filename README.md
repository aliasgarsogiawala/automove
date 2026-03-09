# keepawake

Ever stepped away from your desk for a few minutes, came back, and had to log back in because your screen decided to take a nap? Yeah, this fixes that.

`keepawake.py` is a tiny Python script that quietly nudges your cursor a few pixels every 5 seconds — just enough to trick your system into thinking you're still there. No aggressive movement, no taking over your mouse, just a subtle little wiggle in the background while you go grab a coffee.

---

## What it does

- Moves your cursor in a tiny circle (5px steps) every 5 seconds
- Keeps your screen awake and your session alive
- Stops the moment you hit `Ctrl+C` — no fuss, no background processes left hanging
- Auto-installs its only dependency (`pyautogui`) if you don't have it already

---

## Requirements

- Python 3
- That's pretty much it — the script handles the rest on first run

---

## How to run it

Open a terminal, navigate to the folder, and just run:

```bash
python3 keepawake.py
```

You'll see something like:

```
keepawake running — cursor will nudge every 5s.
Press Ctrl+C (or move mouse to top-left corner) to stop.
```

Leave it running in the background of your terminal. When you're done, come back and hit:

```
Ctrl+C
```

That's it. It'll print `keepawake stopped.` and exit cleanly.

---

## Emergency stop

If for some reason your keyboard isn't reachable, just slam your mouse into the **top-left corner of your screen**. pyautogui has a built-in failsafe that kills the script instantly when that happens.

---

## Tweaking it

At the top of `keepawake.py` there are two variables you can change:

```python
INTERVAL = 5   # how often the cursor moves (in seconds)
RADIUS   = 5   # how far it moves (in pixels)
```

Want it to nudge every 10 seconds? Change `INTERVAL` to `10`. Want an even smaller movement? Drop `RADIUS` to `2` or `3`. It's all up to you.

---

## A note on what it doesn't do

This script only moves your mouse slightly — it does **not** click anything, type anything, or interfere with whatever you're doing on screen. You can keep working normally while it runs in the background in your terminal.

---

That's genuinely all there is to it. Simple script, does one thing, gets out of your way.
