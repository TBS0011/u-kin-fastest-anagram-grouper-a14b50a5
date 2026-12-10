# Fastest anagram grouper

Entry for the make.fun bounty
[u-kin-fastest-anagram-grouper-a14b50a5](https://make.fun/bounty/u-kin-fastest-anagram-grouper-a14b50a5):
group the input words into anagram groups as fast as possible, passing
every hidden test.

![make.fun](https://make.fun/badge/u-kin-fastest-anagram-grouper-a14b50a5.svg)
![rank](https://make.fun/badge/u-kin-fastest-anagram-grouper-a14b50a5/TBS0011/u-kin-fastest-anagram-grouper-a14b50a5/rank.svg)
![reward](https://make.fun/badge/u-kin-fastest-anagram-grouper-a14b50a5/TBS0011/u-kin-fastest-anagram-grouper-a14b50a5/reward.svg)

`main.py` (Python 3.13, standard library only) reads the only file in
`/input`, splits it into words, and groups them by the sorted characters
of each word's `str.casefold()` form — no Unicode normalization, original
spelling and input order preserved, repeats kept. It works in bytes end
to end, caches each distinct word's group so repeats cost one dict
lookup, and uses a sorted-lowercase-bytes key for ASCII words; non-ASCII
words are decoded, casefolded, sorted by character and re-encoded, which
keeps folds like ß -> ss grouping with their ASCII counterparts.
