import os
import hashlib
import numpy as np
from bytecode_features import extract_features

BASE = "dataset/original"


def load_dataset():
    """Load labelled bytecode, skipping invalid and duplicate files."""
    X, y, seen = [], [], set()
    skipped = duplicates = 0

    for folder, label in [("ponzi", 1), ("non_ponzi", 0)]:
        for current, dirs, files in os.walk(os.path.join(BASE, folder)):
            dirs[:] = sorted(d for d in dirs if d != "__MACOSX")

            for name in sorted(files):
                if not name.endswith(".bin"):
                    continue
                path = os.path.join(current, name)
                try:
                    features = extract_features(path)
                    with open(path) as f:
                        code = "".join(f.read().strip().removeprefix("0x").split())
                    digest = hashlib.sha256(bytes.fromhex(code)).hexdigest()
                except (ValueError, OSError):
                    skipped += 1
                    continue
                if digest in seen:
                    duplicates += 1
                    continue
                seen.add(digest)
                X.append(features)
                y.append(label)

    y = np.array(y)
    if len(set(y)) != 2:
        raise ValueError("Need both classes in " + BASE)

    print("Unique contracts:", len(y))
    print("Ponzi:", int(sum(y == 1)), "| Non-Ponzi:", int(sum(y == 0)))
    print("Duplicates removed:", duplicates, "| Skipped:", skipped)
    return np.array(X, dtype=float), y
