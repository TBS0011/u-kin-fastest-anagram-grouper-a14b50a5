"""Fastest anagram grouper (make.fun u-kin-fastest-anagram-grouper-a14b50a5).

Reads the only file in /input (<id>.in), groups its whitespace-separated
words by anagram equivalence under Python's str.casefold() (no Unicode
normalization), and writes /output/<id>.out: one line per group, words in
input order with repeats kept and original spelling preserved, groups in
order of their first word's first appearance.

How it stays fast (measured against the plain sorted-letters dict):

- Two paths. If the input is pure ASCII (one C scan), everything stays in
  bytes: bytes.split() splits on exactly the whitespace set the rules
  define, the group key is the sorted bytes of the lowercased word
  (casefold is lowercasing for ASCII), and the original word bytes go
  straight into the output. Otherwise the input is decoded once and the
  key is the sorted characters of the casefolded word, which avoids a
  decode/encode round trip per word on the Unicode tests.
- One dict serves as both group index and word cache: it maps a group
  key to its group list, and also each distinct word seen to its group
  list. Sharing the namespace is safe: a word byte-equal to some group's
  key is already in sorted folded form, so it belongs to that group; and
  a key equal to some earlier word implies that word was sorted folded
  form too, so the key's group is that word's group. A separate list
  keeps the groups in first-appearance order for output.
- The word cache is adaptive. On repeat-heavy tests it saves most of the
  key computations, but on tests where nearly every word is distinct it
  costs more in dict inserts than it saves. So the first 8,000 words are
  processed with the cache while counting hits; if under 5% of them were
  repeats, the rest are grouped by key lookup only.
"""

import os

SAMPLE = 8000


def group_ascii(words):
    """Group ASCII word bytes; return group lists in first-seen order."""
    groups = {}  # group key or seen word -> group list
    order = []
    get = groups.get
    sample, rest = words[:SAMPLE], words[SAMPLE:]
    hits = 0
    for word in sample:
        group = get(word)
        if group is None:
            key = bytes(sorted(word.lower()))
            group = get(key)
            if group is None:
                group = []
                order.append(group)
                groups[key] = group
            groups[word] = group
        else:
            hits += 1
        group.append(word)
    if hits * 20 >= len(sample):
        for word in rest:
            group = get(word)
            if group is None:
                key = bytes(sorted(word.lower()))
                group = get(key)
                if group is None:
                    group = []
                    order.append(group)
                    groups[key] = group
                groups[word] = group
            group.append(word)
    else:
        for word in rest:
            key = bytes(sorted(word.lower()))
            group = get(key)
            if group is None:
                group = []
                order.append(group)
                groups[key] = group
            group.append(word)
    return order


def group_unicode(words):
    """Group word strings by sorted casefolded characters."""
    groups = {}  # group key or seen word -> group list
    order = []
    get = groups.get
    sample, rest = words[:SAMPLE], words[SAMPLE:]
    hits = 0
    for word in sample:
        group = get(word)
        if group is None:
            key = "".join(sorted(word.casefold()))
            group = get(key)
            if group is None:
                group = []
                order.append(group)
                groups[key] = group
            groups[word] = group
        else:
            hits += 1
        group.append(word)
    if hits * 20 >= len(sample):
        for word in rest:
            group = get(word)
            if group is None:
                key = "".join(sorted(word.casefold()))
                group = get(key)
                if group is None:
                    group = []
                    order.append(group)
                    groups[key] = group
                groups[word] = group
            group.append(word)
    else:
        for word in rest:
            key = "".join(sorted(word.casefold()))
            group = get(key)
            if group is None:
                group = []
                order.append(group)
                groups[key] = group
            group.append(word)
    return order


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    if data.isascii():
        order = group_ascii(data.split())
        out = b"\n".join(b" ".join(group) for group in order)
        if order:
            out += b"\n"
    else:
        order = group_unicode(data.decode("utf-8").split())
        out = "\n".join(" ".join(group) for group in order)
        if order:
            out += "\n"
        out = out.encode("utf-8")

    if name.endswith(".in"):
        name = name[:-3]
    try:
        with open("/output/" + name + ".out", "wb") as f:
            f.write(out)
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name + ".out", "wb") as f:
            f.write(out)


if __name__ == "__main__":
    main()
