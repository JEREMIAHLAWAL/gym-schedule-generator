# cli.py

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Sunday"]
REST_DAY = "Saturday"

GOALS = {"strength", "hypertrophy", "fat_loss", "balanced"}
MUSCLES = {
    "chest", "back", "shoulders",
    "biceps", "triceps", "rear_delts",
    "quads", "hamstrings", "glutes", "calves",
    "core"
}


def ask_yes_no(prompt):
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please enter y or n.")


def ask_training_days():
    selected_days = []

    print("\nSelect your training days (Saturday is always rest):")
    for day in WEEKDAYS:
        if ask_yes_no(f"Lift on {day}? (y/n): "):
            selected_days.append(day)

    if not selected_days:
        print("\nYou must select at least one training day.")
        return ask_training_days()

    return selected_days


def ask_session_length():
    while True:
        try:
            minutes = int(input("\nSession length in minutes: ").strip())
            if 30 <= minutes <= 120:
                return minutes
            print("Please enter a value between 30 and 120.")
        except ValueError:
            print("Please enter a valid number.")


def ask_goal():
    while True:
        goal = input("\nPrimary goal (strength / hypertrophy / fat_loss / balanced): ").strip().lower()
        if goal in GOALS:
            return goal
        print("Invalid goal. Try again.")


def ask_priority(prompt, excluded=None):
    while True:
        muscle = input(prompt).strip().lower()
        if muscle not in MUSCLES:
            print("Invalid muscle group.")
        elif excluded and muscle == excluded:
            print("Secondary priority must be different from primary.")
        else:
            return muscle


def collect_user_config():
    print("Gym Schedule Generator\n")

    training_days = ask_training_days()
    session_length = ask_session_length()
    goal = ask_goal()

    primary = ask_priority("\nPrimary priority muscle: ")
    secondary = ask_priority("Secondary priority muscle: ", excluded=primary)

    return {
        "training_days": training_days,
        "session_length": session_length,
        "goal": goal,
        "primary_priority": primary,
        "secondary_priority": secondary,
        "rest_day": REST_DAY
    }
