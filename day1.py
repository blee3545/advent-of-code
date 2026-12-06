from pathlib import Path


def main():
    input_file = Path(__file__).with_suffix(".txt")
    ids = [int(line) for line in input_file.read_text().splitlines() if line.strip()]
    occurrences = {}
    for item_id in ids:
        if item_id in occurrences:
            occurrences[item_id] += 1
        else:
            occurrences[item_id] = 1

    top_ids = sorted(occurrences, key=occurrences.get, reverse=False)[:3]
    result = 1
    for item_id in top_ids:
        result *= item_id
    print(result)


if __name__ == "__main__":
    main()

