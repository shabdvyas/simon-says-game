#!/usr/bin/env python3
"""Simon Says — watch the colour sequence, then repeat it from memory.

Features: growing sequence, 4 colours, adjustable speed, level
progression, score tracking, graceful failure with your best level.
Run:  python3 simon_says_game.py
"""
import argparse
import random
import sys
import time

COLORS = {"1": "🔴 Red", "2": "🟢 Green", "3": "🔵 Blue", "4": "🟡 Yellow"}
NAMES = {"1": "Red", "2": "Green", "3": "Blue", "4": "Yellow"}


def show_sequence(sequence, delay):
    print("\nWatch carefully...")
    time.sleep(0.6)
    for step in sequence:
        print(f"  👉 {COLORS[step]}", flush=True)
        time.sleep(delay)
    print("\n" * 2 + "Your turn! Repeat the sequence.")


def main():
    parser = argparse.ArgumentParser(description="Simon Says — repeat the growing colour sequence from memory.")
    parser.add_argument("--speed", type=float, default=0.9, help="Seconds shown per colour (default: 0.9)")
    parser.add_argument("--seed", type=int, default=None, help="Random seed for a fixed sequence")
    args = parser.parse_args()
    if args.seed is not None:
        random.seed(args.seed)
    print("=== SIMON SAYS ===")
    print("Colours: 1 = Red, 2 = Green, 3 = Blue, 4 = Yellow.")
    print("Watch the sequence, then type it back as numbers, e.g. '1 3 2' (q to quit).")
    sequence = []
    level = 0
    while True:
        sequence.append(random.choice(list(COLORS)))
        level += 1
        print(f"\n--- Level {level} ---")
        show_sequence(sequence, args.speed)
        try:
            raw = input("Repeat: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGame aborted.")
            return
        if raw.lower() in ("q", "quit"):
            print(f"You stopped at level {level}. Thanks for playing!")
            return
        guess = raw.replace(",", " ").split()
        if guess == sequence:
            print(f"✅ Correct! Level {level} cleared.")
        else:
            expected = " ".join(NAMES[s] for s in sequence)
            print(f"❌ Wrong! The sequence was: {expected}")
            print(f"🏆 You reached level {level}. Best streak: {level - 1} cleared.")
            return


if __name__ == "__main__":
    main()
