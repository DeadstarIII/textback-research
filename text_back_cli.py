#!/usr/bin/env python3
"""Texting-back calculator for the terminal (standard library only).
  python text_back_cli.py                     asks questions
  python text_back_cli.py --m 10 --waited 120 uses flags
Times are in minutes. A toy model from Ruchi Bhatia's paper."""
import argparse
import math

FIELDS = [  # flag, question, default, minimum
    ("m", "Their usual reply time", 10, 0.1),
    ("warmth", "How long the chat stays warm for you", 60, 0.1),
    ("their_warmth", "How long it stays warm for them", 60, 0.1),
    ("receipt", "Read receipt penalty (0 if off)", 0, 0),
    ("waited", "Minutes you've waited for their reply", 120, 0),
    ("window", "How much longer you'd wait", 60, 0.1),
    ("pi", "Chance a second text gets a reply (0-1)", 0.4, 0),
    ("cost", "Awkwardness cost / value of a reply", 0.1, 0),
]
STATUS = {"delivered": (63, 47), "read": (68, 35), "typing": (91, 24)}

def valid(name, x, low):
    return math.isfinite(x) and x >= low and (name != "pi" or x <= 1)

def ask(name, question, default, low):
    while True:
        raw = input(f"{question} [{default}]: ").strip()
        try:
            x = float(raw) if raw else float(default)
        except ValueError:
            x = math.nan
        if valid(name, x, low):
            return x
        print(f"  Enter a number of at least {low}" + (" and at most 1." if name == "pi" else "."))

def delay(m, tau):
    return m * math.log1p(tau / m)

def reply_chance(m, waited, window, sigma=1.5):
    mu = math.log(m) - sigma**2 / 2
    def survive(x):
        return 0.5 * math.erfc((math.log(x) - mu) / (sigma * math.sqrt(2))) if x > 0 else 1.0
    base = survive(waited)
    return 1 - survive(waited + window) / base if base else 0.0

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name, question, default, _ in FIELDS:
        p.add_argument("--" + name.replace("_", "-"), type=float, help=f"{question} (default {default})")
    p.add_argument("--status", choices=STATUS)
    args = vars(p.parse_args())
    interactive = all(v is None for v in args.values())

    v = {}
    for name, question, default, low in FIELDS:
        if interactive:
            v[name] = ask(name, question, default, low)
        else:
            v[name] = default if args[name] is None else args[name]
            if not valid(name, v[name], low):
                p.error(f"--{name.replace('_', '-')} is out of range")
    status = args["status"] or "delivered"
    if interactive:
        while (status := input("Status: delivered/read/typing [delivered]: ").strip() or "delivered") not in STATUS:
            print("  Type delivered, read or typing.")

    m, tau = v["m"], v["warmth"] / (1 + v["receipt"])
    d = delay(m, tau)
    a = b = m
    for _ in range(300):
        a = delay(b, tau)
        b = delay(a, v["their_warmth"])
    q = reply_chance(m, v["waited"], v["window"])
    limit = v["pi"] - v["cost"]
    chance, minutes = STATUS[status]

    print(f"\nREPLY AFTER ABOUT {d:.1f} MIN")
    print("Slower than they usually are." if d > m else "No slower than they usually are.")
    print(f"Long-run pace: you {a:.1f} min, them {b:.1f} min.")
    print(f"\n{'SEND A SECOND TEXT' if q < limit else 'WAIT'}")
    print(f"Unprompted reply chance in the next window: {q:.0%} (second text favoured below {limit:.0%}).")
    if v["waited"] < m:
        print("Note: you've waited less than their usual time, so this rule is unreliable.")
    print(f"Paper's example for '{status}': {chance}% reply chance, about {minutes} min. Not based on your inputs.")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
