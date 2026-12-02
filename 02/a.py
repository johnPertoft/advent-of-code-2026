import argparse


def main(sample: bool = False) -> None:
    filename = "input-sample.txt" if sample else "input.txt"
    with open(filename) as f:
        program = f.read().strip()

    waypoint_order = ['r', 'o', 'y', 'g', 'b', 'v']
    n = len(waypoint_order)
    
    idx_curr = 0  # Always starting on 'r'
    distance = 0

    for waypoint_next in program:
        idx_next = waypoint_order.index(waypoint_next)
        distance += (idx_next - idx_curr) % n or n
        idx_curr = idx_next

    print(distance)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    main(sample=args.sample)
