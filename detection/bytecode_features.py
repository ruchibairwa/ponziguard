from collections import Counter

def extract_features(path):
    with open(path, "r") as f:
        code = f.read().strip().removeprefix("0x")

    code = "".join(code.split())

    if not code or len(code) % 2 != 0:
        raise ValueError("Invalid bytecode length")

    raw = bytes.fromhex(code)
    counts = Counter()
    i = 0
    push_count = 0

    while i < len(raw):
        op = raw[i]
        counts[op] += 1
        i += 1

        if 0x60 <= op <= 0x7f:
            push_count += 1
            i += op - 0x5f

    total = sum(counts.values()) or 1

    features = [counts.get(i, 0) / total for i in range(256)]
    features += [
        len(raw), total, push_count,
        counts.get(0x33, 0),
        counts.get(0x34, 0),
        counts.get(0x55, 0),
        counts.get(0xf1, 0),
        counts.get(0xf4, 0),
        counts.get(0xfa, 0),
        counts.get(0xff, 0),
        counts.get(0x56, 0),
        counts.get(0x57, 0)
    ]

    return features
