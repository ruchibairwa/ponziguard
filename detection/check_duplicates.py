from pathlib import Path
from collections import defaultdict
import hashlib

groups = defaultdict(list)

for label in ["ponzi", "non_ponzi"]:
    folder = Path("dataset/original") / label

    for file in folder.rglob("*.bin"):
        if "__MACOSX" in str(file):
            continue

        data = file.read_bytes().strip()
        digest = hashlib.sha256(data).hexdigest()
        groups[digest].append((label, str(file)))

duplicates = {k: v for k, v in groups.items() if len(v) > 1}

cross_label = [
    v for v in duplicates.values()
    if len({item[0] for item in v}) > 1
]

print("Unique bytecode hashes:", len(groups))
print("Duplicate groups:", len(duplicates))
print("Duplicates across Ponzi/non-Ponzi labels:", len(cross_label))

for group in cross_label[:10]:
    print("\nCross-label duplicate:")
    for label, path in group:
        print(label, path)
