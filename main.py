import argparse
from reports import REPORTS
from services.reader import read_files
from tabulate import tabulate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)

    args = parser.parse_args()

    if args.report not in REPORTS:
        raise ValueError(f"Unknown report: {args.report}")

    data = read_files(args.files)

    report = REPORTS[args.report]()
    result = report.build(data)

    print(tabulate(result, headers="keys", tablefmt="grid"))


if __name__ == "__main__":
    main()