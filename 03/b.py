import argparse


def main(sample: bool = False) -> None:
    filename = "input-sample.txt" if sample else "input.txt"
    with open(filename) as f:
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    main(sample=args.sample)
