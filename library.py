# library.py

from dataclasses import dataclass
from typing import List, Tuple


@dataclass(frozen=True)
class Exercise:
    name: str
    primary: str                 # e.g., "chest", "back", "quads"
    secondary: Tuple[str, ...]   # e.g., ("triceps", "shoulders")
    movement_type: str           # "compound" or "accessory"
    pattern: str                 # e.g., "horizontal_push", "hinge"
    equipment: str               # "barbell", "dumbbell", "cable", "machine", "bodyweight"


# ---- Built-in exercise library (STARTER SET) ----
# You can expand this over time. This is just enough to start testing selection + rotation.

EXERCISES: List[Exercise] = [
    # CHEST (Push / Upper)
    Exercise("Barbell Bench Press", "chest", ("triceps", "shoulders"), "compound", "horizontal_push", "barbell"),
    Exercise("Incline Dumbbell Press", "chest", ("triceps", "shoulders"), "compound", "horizontal_push", "dumbbell"),
    Exercise("Machine Chest Press", "chest", ("triceps",), "compound", "horizontal_push", "machine"),
    Exercise("Cable Fly", "chest", (), "accessory", "horizontal_push", "cable"),
    Exercise("Pec Deck Fly", "chest", (), "accessory", "horizontal_push", "machine"),

    # SHOULDERS (Push / Upper)
    Exercise("Overhead Press", "shoulders", ("triceps",), "compound", "vertical_push", "barbell"),
    Exercise("Dumbbell Shoulder Press", "shoulders", ("triceps",), "compound", "vertical_push", "dumbbell"),
    Exercise("Lateral Raise", "shoulders", (), "accessory", "vertical_push", "dumbbell"),

    # TRICEPS (Push / Upper) (arms are secondary-only in scheduling, but exercises exist)
    Exercise("Triceps Pushdown", "triceps", (), "accessory", "arm_isolation", "cable"),
    Exercise("Overhead Triceps Extension", "triceps", (), "accessory", "arm_isolation", "cable"),

    # BACK (Pull / Upper)
    Exercise("Pull-Up", "back", ("biceps", "rear_delts"), "compound", "vertical_pull", "bodyweight"),
    Exercise("Lat Pulldown", "back", ("biceps",), "compound", "vertical_pull", "cable"),
    Exercise("Barbell Row", "back", ("biceps", "rear_delts"), "compound", "horizontal_pull", "barbell"),
    Exercise("Seated Cable Row", "back", ("biceps",), "compound", "horizontal_pull", "cable"),
    Exercise("Face Pull", "rear_delts", ("back",), "accessory", "horizontal_pull", "cable"),

    # BICEPS (Pull / Upper)
    Exercise("Dumbbell Curl", "biceps", (), "accessory", "arm_isolation", "dumbbell"),
    Exercise("Hammer Curl", "biceps", (), "accessory", "arm_isolation", "dumbbell"),

    # LOWER (Quads / Hamstrings / Glutes / Calves)
    Exercise("Back Squat", "quads", ("glutes",), "compound", "squat", "barbell"),
    Exercise("Leg Press", "quads", ("glutes",), "compound", "squat", "machine"),
    Exercise("Romanian Deadlift", "hamstrings", ("glutes",), "compound", "hinge", "barbell"),
    Exercise("Seated Leg Curl", "hamstrings", (), "accessory", "leg_isolation", "machine"),
    Exercise("Leg Extension", "quads", (), "accessory", "leg_isolation", "machine"),
    Exercise("Hip Thrust", "glutes", ("hamstrings",), "compound", "hinge", "barbell"),
    Exercise("Standing Calf Raise", "calves", (), "accessory", "leg_isolation", "machine"),

    # CORE
    Exercise("Cable Crunch", "core", (), "accessory", "core_flexion", "cable"),
    Exercise("Plank", "core", (), "accessory", "core_anti_extension", "bodyweight"),
]


# ---- Simple helpers (no over-engineering) ----

def all_exercises():
    return EXERCISES


def filter_by_primary(primary_muscle: str) -> List[Exercise]:
    return [e for e in EXERCISES if e.primary == primary_muscle]


def filter_by(
        allowed_primary: set,
        movement_type: str = None,
        pattern: str = None
) -> List[Exercise]:
    results = []
    for e in EXERCISES:
        if e.primary not in allowed_primary:
            continue
        if movement_type is not None and e.movement_type != movement_type:
            continue
        if pattern is not None and e.pattern != pattern:
            continue
        results.append(e)
    return results
