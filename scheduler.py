# scheduler.py

WEEK_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def build_week_plan(training_days, labels, rest_day="Saturday"):
    """
    Returns a list of dicts in WEEK_ORDER. Each dict has:
    - day
    - status: "TRAIN" | "REST" | "OFF"
    - label: focus label if TRAIN else None
    """
    training_set = set(training_days)

    # Assign labels in order to the selected training days (already in weekday order from CLI)
    day_to_label = {}
    for i, day in enumerate(training_days):
        day_to_label[day] = labels[i]

    week = []
    for day in WEEK_ORDER:
        if day == rest_day:
            week.append({"day": day, "status": "REST", "label": None})
        elif day in training_set:
            week.append({"day": day, "status": "TRAIN", "label": day_to_label[day]})
        else:
            week.append({"day": day, "status": "OFF", "label": None})

    return week
