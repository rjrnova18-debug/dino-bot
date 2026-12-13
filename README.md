# Dino Bot

A Python bot that plays the Chrome Dinosaur Game by itself, using screen pixels:
it **sees** the road ahead, **decides** whether to jump, and **acts** by pressing a key —
dozens of times per second. A small Tkinter window turns it on and off.

> 🚧 Work in progress — part of my [100 Days of Code](https://github.com/rjrnova18-debug) portfolio (project 06 of 13).

## How it works

    capture a strip of the screen ──► any obstacle? ──► jump!
             (mss)                     (numpy)         (pynput)
               ▲                                           │
               └───────────────── repeat ◄─────────────────┘

The detection compares each pixel against the current **background color**,
so it keeps working when the game switches to night mode.

## Planned features

- [ ] Jump over cacti (MVP)
- [ ] Control window: start/stop button, 3-second countdown, `F8` global hotkey, `Esc` emergency stop
- [ ] Look further ahead as the game speeds up
- [ ] Duck under birds
- [ ] Tests with saved screenshots

## Getting started

Requires Windows and Python 3.12.

    git clone https://github.com/rjrnova18-debug/dino-bot.git
    cd dino-bot
    py -3.12 -m venv venv
    source venv/Scripts/activate      # Git Bash
    pip install -r requirements.txt

Usage instructions will be added once the MVP works.
