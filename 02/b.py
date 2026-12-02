import argparse
from collections import Counter
from functools import cache


def main(sample: bool = False) -> None:
    filename = "input-sample.txt" if sample else "input.txt"
    with open(filename) as f:
        program = f.read().strip()

    counts = Counter(program)
    waypoint_order = ['r', 'o', 'y', 'g', 'b', 'v']
    n = len(waypoint_order)

    @cache
    def furthest_candidates(src):
        idx_src = waypoint_order.index(src)
        return [
            (waypoint_order[(idx_src - offset) % n], n - offset)
            for offset in range(n)
        ]

    waypoint_curr = 'r'
    distance = 0

    while counts.total():
        for waypoint_next, d in furthest_candidates(waypoint_curr):
            if counts[waypoint_next]:
                distance += d
                waypoint_curr = waypoint_next
                counts[waypoint_next] -= 1
                break

    print(distance)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    main(sample=args.sample)
