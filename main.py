#!/usr/bin/env python3
"""Best One Line of Python.

Writes one line of Python (<=500 chars) to /output/entry.txt: a Luhn
checksum validator for a credit-card number, compressed to a single
expression. The line prints True for the Visa test card
4532015112830366 and False if any digit is changed.
"""

import os

LINE = "print(sum(int(d) if i%2==0 else 2*int(d)-9*(int(d)>=5) for i,d in enumerate('4532015112830366'[::-1]))%10==0)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
