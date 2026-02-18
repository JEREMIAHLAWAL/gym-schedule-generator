from cli import collect_user_config
from templates import SPLIT_TEMPLATES
from scheduler import build_week_plan
from utils import print_week_blocks
from dispatcher import build_workout_for_label

def training_load_check(week, goal):
    goal_ranges = {
        "strength": (60, 90),
        "hypertrophy": (80, 140),
        "fat_loss": (70, 120),
        "balanced": (70, 120),
    }

    low, high = goal_ranges[goal]

    total_sets = 0
    for day in week:
        if day.get("status") == "TRAIN":
            workout = day.get("workout") or []
            for ex in workout:
                total_sets += int(ex.get("sets", 0))

    if total_sets < low:
        status = "You could do more"
        note = f"Weekly volume looks low for {goal}. Consider adding a few sets next week."
    elif total_sets > high:
        status = "Potential overtraining"
        note = f"Weekly volume looks high for {goal}. Consider trimming accessory volume next week."
    else:
        status = "OK"
        note = f"Weekly volume is in a normal range for {goal}."

    return total_sets, status, note

def main():
    config = collect_user_config()

    num_days = len(config["training_days"])
    labels = SPLIT_TEMPLATES[num_days]

    week = build_week_plan(
        training_days=config["training_days"],
        labels=labels,
        rest_day=config["rest_day"]
    )

    # Attach workouts to training days
    for day in week:
        if day["status"] == "TRAIN":
            day["workout"] = build_workout_for_label(day["label"], config)

    # Print full schedule
    print("\n=== Weekly Schedule ===\n")
    for day in week:
        if day["status"] == "TRAIN":
            print(f"{day['day']} — {day['label']}")

            workout = day.get("workout") or []

            for ex in workout:
                print(f"  - {ex['name']} — {ex['sets']}×{ex['reps']}")
            print()

        elif day["status"] == "REST":
            print(f"{day['day']} — Rest Day\n")
        else:
            print(f"{day['day']} — Off\n")

    total_sets, status, note = training_load_check(week, config["goal"])
    print("=== Training Load Check ===")
    print(f"Total weekly sets: {total_sets}")
    print(f"Status: {status}")
    print(note)
    print()



if __name__ == "__main__":
    main()
