import csv
import os
import re
from typing import List, Tuple

RAW_FILE = "scores.csv"


def parse_score(token: str) -> float:
    """
    Parse a score token into float.
    Rules:
    - Only '.' is allowed as decimal separator.
    - If token contains ',', '٫', '،' -> error.
    - Must be a valid float otherwise.
    """
    s = token.strip()

    # Reject common non-dot decimal separators
    if any(ch in s for ch in [",", "٫", "،"]):
        raise ValueError(f"Invalid score {token!r}: use '.' for decimals (e.g., 12.5).")

    try:
        return float(s)
    except ValueError:
        raise ValueError(f"Invalid score: {token!r}")


def parse_line(line: str) -> Tuple[str, List[float]]:
    """
    Parses a single input line in format:
        name,score,score,...

    Validates:
    - Name must be non-empty
    - Name must contain only English letters and spaces
    - At least one score must exist
    - Scores must be numbers (float allowed) but decimals must use '.'
    """
    parts = [p.strip() for p in line.strip().split(",") if p.strip() != ""]
    if len(parts) < 2:
        raise ValueError("Format must be: name,score,score,...")

    name = parts[0]

    # ---- Name validation ----
    if not name:
        raise ValueError("Name cannot be empty.")

    if not re.fullmatch(r"[A-Za-z ]+", name):
        raise ValueError("Name must contain only English letters and spaces.")

    scores: List[float] = []
    for x in parts[1:]:
        scores.append(parse_score(x))

    return name, scores


def read_raw_csv(path: str) -> List[Tuple[str, List[float]]]:
    """
    Reads raw CSV file and returns data as:
        [(name, [scores...]), ...]

    If the file is empty or doesn't exist, returns an empty list.
    Raises ValueError if CSV format is invalid or any score is invalid.
    """
    if not os.path.exists(path):
        return []

    with open(path, "r", newline="", encoding="utf-8") as f:
        content = f.read().strip()
        if content == "":
            return []

    rows: List[Tuple[str, List[float]]] = []
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        if not reader.fieldnames or "name" not in reader.fieldnames:
            raise ValueError("Invalid CSV format (missing 'name' column).")

        score_fields = [fn for fn in reader.fieldnames if fn != "name"]

        for row in reader:
            name = (row.get("name") or "").strip()
            if not name:
                continue

            scores: List[float] = []
            for sf in score_fields:
                val = (row.get(sf) or "").strip()
                if val == "":
                    continue
                scores.append(parse_score(val))

            rows.append((name, scores))

    return rows


def write_raw_csv(rows: List[Tuple[str, List[float]]], path: str) -> None:
    """
    Writes raw score data into CSV.
    Columns are generated dynamically based on the maximum number of scores across rows.
    If rows is empty, creates/clears the file.
    """
    if not rows:
        with open(path, "w", encoding="utf-8"):
            pass
        return

    max_k = max(len(scores) for _, scores in rows)
    header = ["name"] + [f"score_{i}" for i in range(1, max_k + 1)]

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)

        for name, scores in rows:
            padded = scores + [""] * (max_k - len(scores))
            writer.writerow([name] + padded)


def input_data_loop() -> None:
    """
    Option 1:
    Continuously receives user input until 'exit' is typed.
    Appends new data to existing file content (if any).
    """
    all_rows: List[Tuple[str, List[float]]] = []

    if os.path.exists(RAW_FILE):
        try:
            all_rows = read_raw_csv(RAW_FILE)
        except Exception:
            all_rows = []

    new_rows: List[Tuple[str, List[float]]] = []

    print("Enter lines in format: name,score,score,...")
    print("Decimal is allowed ONLY with '.' (example: 12.5).")
    print("Type 'exit' to stop input.")

    while True:
        line = input("> ").strip()
        if line.lower() == "exit":
            break
        if not line:
            continue

        try:
            new_rows.append(parse_line(line))
        except ValueError as e:
            print(f"Error: {e}")

    if not new_rows:
        print("No new data added.")
        return

    all_rows.extend(new_rows)
    write_raw_csv(all_rows, RAW_FILE)
    print(f"Data saved/updated in {RAW_FILE}.")


def avg(scores: List[float]) -> float:
    """Returns average of a list of scores."""
    return sum(scores) / len(scores) if scores else 0.0


def get_name_avg_list() -> List[Tuple[str, float]]:
    """
    Returns list of:
        [(name, average_score), ...]
    If RAW_FILE doesn't exist (or is empty), returns [].
    """
    data = read_raw_csv(RAW_FILE)
    return [(name, avg(scores)) for name, scores in data]


def write_name_avg_csv(items: List[Tuple[str, float]], out_path: str) -> None:
    """Writes (name, average) pairs to CSV."""
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for name, a in items:
            writer.writerow([name, a])


def task1() -> None:
    """Task 1: Write averages in original order."""
    items = get_name_avg_list()
    write_name_avg_csv(items, "task1.csv")
    print("Output created: task1.csv")


def task2() -> None:
    """Task 2: Sort averages ascending (tie-breaker: name)."""
    items = get_name_avg_list()
    items.sort(key=lambda x: (x[1], x[0]))
    write_name_avg_csv(items, "task2.csv")
    print("Output created: task2.csv")


def task3() -> None:
    """Task 3: Top three highest averages."""
    items = get_name_avg_list()
    items.sort(key=lambda x: (-x[1], x[0]))
    write_name_avg_csv(items[:3], "task3.csv")
    print("Output created: task3.csv")


def task4() -> None:
    """Task 4: Lowest average (no name)."""
    items = get_name_avg_list()

    if not items:
        lowest = 0.0
    else:
        items.sort(key=lambda x: (x[1], x[0]))
        lowest = items[0][1]

    with open("task4.csv", "w", encoding="utf-8") as f:
        f.write(str(lowest))

    print("Output created: task4.csv")


def task5() -> None:
    """Task 5: Overall average of averages."""
    items = get_name_avg_list()
    avgs = [a for _, a in items]
    overall = (sum(avgs) / len(avgs)) if avgs else 0.0

    with open("task5.csv", "w", encoding="utf-8") as f:
        f.write(str(overall))

    print("Output created: task5.csv")


def print_menu() -> None:
    print("\n=== MENU ===")
    print("0) Exit")
    print("1) Enter data (type 'exit' to stop)")
    print("2) Task 1: Average per person -> task1.csv")
    print("3) Task 2: Sorted averages ascending -> task2.csv")
    print("4) Task 3: Top three averages -> task3.csv")
    print("5) Task 4: Lowest average -> task4.csv")
    print("6) Task 5: Overall average -> task5.csv")


def safe_run(fn) -> None:
    """Runs a function safely without crashing the program."""
    try:
        fn()
    except Exception as e:
        print(f"Error: {e}")


def main() -> None:
    while True:
        print_menu()
        choice = input("Your choice: ").strip()

        if choice == "0":
            print("Exiting program.")
            break
        elif choice == "1":
            safe_run(input_data_loop)
        elif choice == "2":
            safe_run(task1)
        elif choice == "3":
            safe_run(task2)
        elif choice == "4":
            safe_run(task3)
        elif choice == "5":
            safe_run(task4)
        elif choice == "6":
            safe_run(task5)
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
