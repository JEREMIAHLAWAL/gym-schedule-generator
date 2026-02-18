# rules.py

# Session length → total exercises
def exercises_per_session(session_length):
    if session_length <= 45:
        return 4
    if session_length <= 60:
        return 5
    if session_length <= 75:
        return 6
    return 7


# Goal → sets per exercise
SETS_BY_GOAL = {
    "strength": {
        "compound": 4,
        "accessory": 3
    },
    "hypertrophy": {
        "compound": 4,
        "accessory": 3
    },
    "fat_loss": {
        "compound": 3,
        "accessory": 2
    },
    "balanced": {
        "compound": 3,
        "accessory": 3
    }
}


def sets_for(goal, movement_type):
    return SETS_BY_GOAL[goal][movement_type]


# Compound limits per session
def compound_limit():
    return 2
