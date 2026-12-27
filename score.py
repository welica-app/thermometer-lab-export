"""Compares a copy with the lab's file and counts the cells that are the same.

python3 score.py measurements.csv copy.csv
You do not have to read or change this file."""
import csv
import sys


def read(path):
    try:
        with open(path, encoding="utf-8", newline="") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"There is no file {path}. Did you make the copy first?")


def in_order(rows):
    try:
        places = [int(row["position"]) for row in rows]
    except (KeyError, TypeError, ValueError):
        return False
    return places == sorted(places)


def main():
    if len(sys.argv) != 3:
        sys.exit("Type two files: the lab's file, then the copy.")
    lab, copy = read(sys.argv[1]), read(sys.argv[2])
    found = {row.get("record_id"): row for row in copy}
    same = sum(found.get(row["record_id"], {}).get(name) == cell for row in lab for name, cell in row.items())
    print(f"{same} of {sum(map(len, lab))} cells are the same.")
    if sorted(row["record_id"] for row in lab) != sorted(str(row.get("record_id")) for row in copy):
        print("The copy does not hold the same records as the lab's file.")
    else:
        print("The order is right." if in_order(copy) else "The order is wrong.")
    print("A cell is the same when every character is the same. The quotes that CSV puts around a cell do not count.")


if __name__ == "__main__":
    main()
