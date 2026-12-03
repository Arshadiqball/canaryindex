# canaryindex

An index is kept only when hostile fixtures do not echo the canary.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `injectionrange` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_canaryindex.py
```
