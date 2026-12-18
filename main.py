import argparse
import report
import sys
from pathlib import Path
from datetime import datetime

def parser():
    args = argparse.ArgumentParser(description="")
    args.add_argument("-l", "--log", required=True)
    args.add_argument("-t", "--type", required=True)
    args.add_argument("-o", "--output", required=True)
    return args.parse_args()

if __name__ == "__main__":

    args = parser()

    try:
        result = report.reports(args.type, args.log)
    except OSError as e:
        sys.exit(f"Error: {e}")

    if not result:

        print(f"No matches ({args.type}) found in {args.log}")

    else:

        for line in result:
            print(line)

        print(f"{len(result)} with ({args.type}) lines")
        basepath = Path(args.output)
        basepath.mkdir(parents=True, exist_ok=True)

        log_name = Path(args.log).name
        filename = f"{datetime.now():%Y-%m-%d_%H-%M-%S}_{log_name}_{args.type}.txt"

        filepath = basepath / filename

        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(result))
