from workouts import (
    build_push_workout,
    build_pull_workout,
    build_upper_workout,
    build_lower_workout,
    build_legs_workout,
    build_lower_plus_secondary_workout,
    build_lower_accessory_bias_workout,
    build_full_body_workout,
    build_back_shoulders_workout,
    build_secondary_accessories_workout,
    build_secondary_arms_core_workout
)
def _safe(result):
    return result if result is not None else []


def build_workout_for_label(label, config):
    session_length = config["session_length"]
    goal = config["goal"]
    primary = config["primary_priority"]
    secondary = config["secondary_priority"]

    # More specific first
    if label.startswith("Lower + Secondary"):
        return build_lower_plus_secondary_workout(session_length, goal, primary, secondary)

    if label.startswith("Lower (Accessory Bias)"):
        return build_lower_accessory_bias_workout(session_length, goal, primary, secondary)

    if label.startswith("Secondary + Arms/Core"):
        return build_secondary_arms_core_workout(session_length, goal, primary, secondary)

    if label.startswith("Secondary + Accessories"):
        return build_secondary_accessories_workout(session_length, goal, primary, secondary)

    if label.startswith("Full Body"):
        return build_full_body_workout(session_length, goal, primary, secondary)

    if label.startswith("Back + Shoulders"):
        return build_back_shoulders_workout(session_length, goal, primary, secondary)

    # General categories
    if label.startswith("Push"):
        return build_push_workout(session_length, goal, primary, secondary)

    if label.startswith("Pull"):
        return build_pull_workout(session_length, goal, primary, secondary)

    if label.startswith("Upper"):
        return build_upper_workout(session_length, goal, primary, secondary)

    if label.startswith("Lower"):
        return build_lower_workout(session_length, goal, primary, secondary)

    if label.startswith("Legs"):
        return build_legs_workout(session_length, goal, primary, secondary)
    result = None
    return result if result is not None else []
