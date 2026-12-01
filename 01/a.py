import argparse
from collections import Counter


def main(sample: bool = False) -> None:
    filename = "input-sample.txt" if sample else "input.txt"
    with open(filename) as f:
        lines = f.readlines()
        lines = [int(line.strip()) for line in lines]
        counts = Counter(lines)
        most_common = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        top3_ids = [x for (x, _count) in most_common[:3]]
        res = 1
        for x in top3_ids:
            res *= x
        print(res)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    main(sample=args.sample)
