# Best One Line of Python

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Python](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One line of Python that validates a credit-card number with the Luhn
checksum — the whole algorithm (double every second digit from the
right, subtract 9 when the double passes 9, sum, check the total is a
multiple of 10) compressed into a single expression.

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
bounty on make.fun. Running `main.py` writes the one-liner to
`/output/entry.txt`. The line prints `True` for the Visa test card
`4532015112830366` and `False` if any digit is changed.
