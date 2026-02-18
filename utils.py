# utils.py

def print_week_blocks(week):
    print("\n=== Weekly Schedule ===\n")
    for entry in week:
        day = entry["day"]
        status = entry["status"]

        if status == "TRAIN":
            print(f"{day} — {entry['label']}")
            print("-" * (len(day) + 3 + len(entry["label"])))
            print()  # blank line between blocks
        elif status == "REST":
            print(f"{day} — Rest Day")
            print("-" * (len(day) + 11))
            print()
        else:
            print(f"{day} — Off")
            print("-" * (len(day) + 6))
            print()
