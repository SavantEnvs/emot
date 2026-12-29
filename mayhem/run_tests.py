#!/usr/bin/env python3
"""Known-answer tests for emot (run via the emot-tests ELF launcher). Prints `RESULT passed=N failed=M`."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from emot.core import emot  # noqa: E402

TEXT = "I love python ☮ 🙂 ❤ :-) :-( :-)))"
O = emot()

CASES = [
    ('emoji known text', O.emoji(TEXT), {
        'value': ['☮', '🙂', '❤'], 'location': [[14, 15], [16, 17], [18, 19]],
        'mean': [':peace_symbol:', ':slightly_smiling_face:', ':red_heart:'], 'flag': True}),
    ('emoticons known text', O.emoticons(TEXT), {
        'value': [':-)', ':-(', ':-)))'], 'location': [[20, 23], [24, 27], [28, 33]],
        'mean': ['Happy face smiley', 'Frown, sad, angry or pouting', 'Very very Happy face or smiley'],
        'flag': True}),
    ('emoji none', O.emoji('plain text'), {'value': [], 'location': [], 'mean': [], 'flag': False}),
    ('emoticons none', O.emoticons('plain text'), {'value': [], 'location': [], 'mean': [], 'flag': False}),
    ('emoji single', O.emoji('x🙂')['mean'], [':slightly_smiling_face:']),
    ('emoticons single', O.emoticons('hi :-)')['mean'], ['Happy face smiley']),
]

passed = failed = 0
for name, got, want in CASES:
    if got == want:
        passed += 1
    else:
        failed += 1
        print(f'FAIL {name}: got {got!r} want {want!r}')
print(f'RESULT passed={passed} failed={failed}')
sys.exit(1 if failed else 0)
