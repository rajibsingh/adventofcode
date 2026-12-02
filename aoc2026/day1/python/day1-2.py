
from pathlib import Path
from collections import Counter
from math import prod

# reading the file
SAMPLE = False
filename = "sample-input.txt" if SAMPLE else "input.txt"
path = Path(__file__).resolve().parent.parent / "res" / filename
data = [int(line) for line in path.read_text().splitlines()]

# counting iterations
counts = Counter(data)
least3 = counts.most_common()[-3:]

#multiply
answer = prod(number for number, count in least3)
print(answer)
