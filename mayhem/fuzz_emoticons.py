#!/usr/bin/env python3
"""Atheris harness: emot().emoticons(text) on fuzzed unicode text."""
import os
import sys

import atheris

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

with atheris.instrument_imports(include=['emot']):
    from emot.core import emot

# Built once: the regex compilation is slow and the object is read-only afterwards.
OBJ = emot()


def TestOneInput(data):
    fdp = atheris.FuzzedDataProvider(data)
    text = fdp.ConsumeUnicodeNoSurrogates(fdp.ConsumeIntInRange(0, 2000))
    res = OBJ.emoticons(text)
    assert set(res) == {'value', 'location', 'mean', 'flag'}
    assert res['flag'] == (len(res['value']) > 0)
    assert len(res['value']) == len(res['location'])
    for (a, b) in res['location']:
        assert 0 <= a <= b <= len(text)


def main():
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()


if __name__ == '__main__':
    main()
