# workouts.py

from rules import exercises_per_session, sets_for, compound_limit
from library import all_exercises


# Goal → rep ranges (V1 defaults)
REP_RANGES = {
    "strength": {
        "compound": "3-6",
        "accessory": "6-10"
    },
    "hypertrophy": {
        "compound": "6-10",
        "accessory": "10-15"
    },
    "fat_loss": {
        "compound": "6-10",
        "accessory": "10-15"
    },
    "balanced": {
        "compound": "5-8",
        "accessory": "8-12"
    }
}


# ---------- Helpers ----------

def _pick_first(pool, used_names):
    for ex in pool:
        if ex.name not in used_names:
            used_names.add(ex.name)
            return ex
    return None


def _pool(primary_set=None, movement_type=None, patterns=None):
    patterns = patterns or set()
    results = []
    for ex in all_exercises():
        if primary_set is not None and ex.primary not in primary_set:
            continue
        if movement_type is not None and ex.movement_type != movement_type:
            continue
        if patterns and ex.pattern not in patterns:
            continue
        results.append(ex)
    return results


# ---------- Push Day ----------

def build_push_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)
    max_compounds = compound_limit()

    used = set()
    workout = []

    allowed = {"chest", "shoulders", "triceps"}

    compound_sets = sets_for(goal, "compound")
    accessory_sets = sets_for(goal, "accessory")

    compound_reps = REP_RANGES[goal]["compound"]
    accessory_reps = REP_RANGES[goal]["accessory"]

    # Compounds (1–2 max)
    chest_compounds = _pool(primary_set={"chest"}, movement_type="compound")
    shoulder_compounds = _pool(primary_set={"shoulders"}, movement_type="compound")

    first = _pick_first(chest_compounds, used) or _pick_first(shoulder_compounds, used)
    if first:
        workout.append({
            "name": first.name,
            "sets": compound_sets,
            "reps": compound_reps,
            "type": "compound"
        })

    if len(workout) < max_compounds:
        second = _pick_first(shoulder_compounds, used) or _pick_first(chest_compounds, used)
        if second:
            workout.append({
                "name": second.name,
                "sets": compound_sets,
                "reps": compound_reps,
                "type": "compound"
            })

    # Accessories
    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle):
        pool = _pool(primary_set={muscle}, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({
                "name": ex.name,
                "sets": accessory_sets,
                "reps": accessory_reps,
                "type": "accessory"
            })
            return True
        return False

    priority_order = []
    if primary_priority in allowed:
        priority_order.append(primary_priority)
    if secondary_priority in allowed and secondary_priority not in priority_order:
        priority_order.append(secondary_priority)

    for m in ("chest", "shoulders", "triceps"):
        if m not in priority_order:
            priority_order.append(m)

    i = 0
    while remaining > 0:
        muscle = priority_order[i % len(priority_order)]
        added = add_accessory_for(muscle)

        if not added:
            fallback = _pool(primary_set=allowed, movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({
                    "name": ex.name,
                    "sets": accessory_sets,
                    "reps": accessory_reps,
                    "type": "accessory"
                })
            else:
                break

        remaining -= 1
        i += 1

    return workout


# ---------- Pull Day ----------

def build_pull_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)
    max_compounds = compound_limit()

    used = set()
    workout = []

    allowed = {"back", "biceps", "rear_delts"}

    compound_sets = sets_for(goal, "compound")
    accessory_sets = sets_for(goal, "accessory")

    compound_reps = REP_RANGES[goal]["compound"]
    accessory_reps = REP_RANGES[goal]["accessory"]

    # Compounds (1–2 max)
    back_compounds = _pool(primary_set={"back"}, movement_type="compound")

    first = _pick_first(back_compounds, used)
    if first:
        workout.append({
            "name": first.name,
            "sets": compound_sets,
            "reps": compound_reps,
            "type": "compound"
        })

    if len(workout) < max_compounds:
        second = _pick_first(back_compounds, used)
        if second:
            workout.append({
                "name": second.name,
                "sets": compound_sets,
                "reps": compound_reps,
                "type": "compound"
            })

    # Accessories
    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle):
        pool = _pool(primary_set={muscle}, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({
                "name": ex.name,
                "sets": accessory_sets,
                "reps": accessory_reps,
                "type": "accessory"
            })
            return True
        return False

    priority_order = []
    if primary_priority in allowed:
        priority_order.append(primary_priority)
    if secondary_priority in allowed and secondary_priority not in priority_order:
        priority_order.append(secondary_priority)

    for m in ("back", "rear_delts", "biceps"):
        if m not in priority_order:
            priority_order.append(m)

    i = 0
    while remaining > 0:
        muscle = priority_order[i % len(priority_order)]
        added = add_accessory_for(muscle)

        if not added:
            fallback = _pool(primary_set=allowed, movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({
                    "name": ex.name,
                    "sets": accessory_sets,
                    "reps": accessory_reps,
                    "type": "accessory"
                })
            else:
                break

                remaining -= 1
        i += 1

    return workout


def build_upper_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)
    max_compounds = compound_limit()

    used = set()
    workout = []

    allowed = {"chest", "back", "shoulders", "biceps", "triceps", "rear_delts"}

    compound_sets = sets_for(goal, "compound")
    accessory_sets = sets_for(goal, "accessory")

    compound_reps = REP_RANGES[goal]["compound"]
    accessory_reps = REP_RANGES[goal]["accessory"]

    # Compounds (1–2 max): prefer primary if it's a major upper muscle, else default chest/back
    def compound_pool_for(muscle):
        return _pool(primary_set={muscle}, movement_type="compound")

    # Pick first compound
    first_pool = []
    if primary_priority in {"chest", "back", "shoulders"}:
        first_pool = compound_pool_for(primary_priority)
    else:
        first_pool = compound_pool_for("chest") + compound_pool_for("back")

    first = _pick_first(first_pool, used)
    if first:
        workout.append({"name": first.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    # Pick second compound (try to balance with opposite if possible)
    if len(workout) < max_compounds:
        second_pool = []
        if first and first.primary == "chest":
            second_pool = compound_pool_for("back") + compound_pool_for("shoulders")
        elif first and first.primary == "back":
            second_pool = compound_pool_for("chest") + compound_pool_for("shoulders")
        else:
            second_pool = compound_pool_for("back") + compound_pool_for("chest")

        second = _pick_first(second_pool, used)
        if second:
            workout.append({"name": second.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle):
        pool = _pool(primary_set={muscle}, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            return True
        return False

    # Priority bias (only if priorities are in upper allowed set)
    priority_order = []
    if primary_priority in allowed:
        priority_order.append(primary_priority)
    if secondary_priority in allowed and secondary_priority not in priority_order:
        priority_order.append(secondary_priority)

    # Then a sensible upper balance order
    for m in ("chest", "back", "shoulders", "rear_delts", "biceps", "triceps"):
        if m not in priority_order:
            priority_order.append(m)

    i = 0
    while remaining > 0:
        muscle = priority_order[i % len(priority_order)]
        added = add_accessory_for(muscle)

        if not added:
            fallback = _pool(primary_set=allowed, movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            else:
                break

        remaining -= 1
        i += 1
        return workout
# ---------- Lower Day ----------

def build_lower_workout(session_length, goal, primary_priority, secondary_priority, accessory_bias=False):
    total_exercises = exercises_per_session(session_length)
    max_compounds = 1 if accessory_bias else compound_limit()

    used = set()
    workout = []

    allowed = {"quads", "hamstrings", "glutes", "calves"}

    compound_sets = sets_for(goal, "compound")
    accessory_sets = sets_for(goal, "accessory")

    compound_reps = REP_RANGES[goal]["compound"]
    accessory_reps = REP_RANGES[goal]["accessory"]

    # Compounds (prefer primary if it's lower)
    lower_compounds = _pool(primary_set=allowed, movement_type="compound")
    quad_compounds = _pool(primary_set={"quads"}, movement_type="compound")
    ham_compounds = _pool(primary_set={"hamstrings"}, movement_type="compound")
    glute_compounds = _pool(primary_set={"glutes"}, movement_type="compound")

    first_pool = []
    if primary_priority in allowed:
        first_pool = _pool(primary_set={primary_priority}, movement_type="compound")
    else:
        first_pool = quad_compounds + ham_compounds + glute_compounds

    first = _pick_first(first_pool, used) or _pick_first(lower_compounds, used)
    if first:
        workout.append({"name": first.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    # Second compound if allowed (try to balance squat/hinge-ish by just switching muscle)
    if len(workout) < max_compounds:
        second_pool = []
        if first and first.primary in {"quads"}:
            second_pool = ham_compounds + glute_compounds
        elif first and first.primary in {"hamstrings"}:
            second_pool = quad_compounds + glute_compounds
        else:
            second_pool = quad_compounds + ham_compounds

        second = _pick_first(second_pool, used)
        if second:
            workout.append({"name": second.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle):
        pool = _pool(primary_set={muscle}, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            return True
        return False

    # Priority bias for lower
    priority_order = []
    if primary_priority in allowed:
        priority_order.append(primary_priority)
    if secondary_priority in allowed and secondary_priority not in priority_order:
        priority_order.append(secondary_priority)

    for m in ("quads", "hamstrings", "glutes", "calves"):
        if m not in priority_order:
            priority_order.append(m)

    i = 0
    while remaining > 0:
        muscle = priority_order[i % len(priority_order)]
        added = add_accessory_for(muscle)

        if not added:
            fallback = _pool(primary_set=allowed, movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            else:
                break

        remaining -= 1
        i += 1

    return workout


def build_legs_workout(session_length, goal, primary_priority, secondary_priority):
    # V1: legs is the same as lower
    return build_lower_workout(session_length, goal, primary_priority, secondary_priority)


# ---------- Lower + Secondary ----------

def build_lower_plus_secondary_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)

    # Reserve 1 slot for secondary if secondary is NOT a lower muscle (or is core)
    reserve_secondary = secondary_priority not in {"quads", "hamstrings", "glutes", "calves"}

    lower_length = session_length
    lower_goal = goal

    if not reserve_secondary:
        return build_lower_workout(lower_length, lower_goal, primary_priority, secondary_priority)

    # Build a lower day with one fewer exercise by faking a shorter session bucket
    # (simple V1 approach: just build normally then swap last accessory)
    workout = build_lower_workout(lower_length, lower_goal, primary_priority, secondary_priority)

    # Replace last accessory with a secondary accessory if possible
    secondary_pool = _pool(primary_set={secondary_priority}, movement_type="accessory")
    if secondary_pool:
        # find last accessory index
        last_idx = None
        for i in range(len(workout) - 1, -1, -1):
            if workout[i]["type"] == "accessory":
                last_idx = i
                break

        if last_idx is not None:
            used_names = {w["name"] for w in workout}
            ex = _pick_first(secondary_pool, used_names)
            if ex:
                workout[last_idx] = {
                    "name": ex.name,
                    "sets": sets_for(goal, "accessory"),
                    "reps": REP_RANGES[goal]["accessory"],
                    "type": "accessory"
                }

    return workout


# ---------- Lower (Accessory Bias) ----------

def build_lower_accessory_bias_workout(session_length, goal, primary_priority, secondary_priority):
    return build_lower_workout(session_length, goal, primary_priority, secondary_priority, accessory_bias=True)


# ---------- Full Body ----------

def build_full_body_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)
    used = set()
    workout = []

    compound_sets = sets_for(goal, "compound")
    accessory_sets = sets_for(goal, "accessory")

    compound_reps = REP_RANGES[goal]["compound"]
    accessory_reps = REP_RANGES[goal]["accessory"]

    # 1 lower compound
    lower_compounds = _pool(primary_set={"quads", "hamstrings", "glutes"}, movement_type="compound")
    lower_first = _pick_first(lower_compounds, used)
    if lower_first:
        workout.append({"name": lower_first.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    # 1 upper compound (prefer primary if upper)
    upper_compounds = _pool(primary_set={"chest", "back", "shoulders"}, movement_type="compound")
    preferred_upper = []
    if primary_priority in {"chest", "back", "shoulders"}:
        preferred_upper = _pool(primary_set={primary_priority}, movement_type="compound")
    upper_first = _pick_first(preferred_upper, used) or _pick_first(upper_compounds, used)
    if upper_first and len(workout) < compound_limit():
        workout.append({"name": upper_first.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle_set):
        pool = _pool(primary_set=muscle_set, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            return True
        return False

    # accessory bias toward priorities, then balance upper/lower, then core
    priority_order = []
    for m in (primary_priority, secondary_priority):
        if m and m not in priority_order:
            priority_order.append(m)

    buckets = [
        {"chest", "back", "shoulders"},
        {"quads", "hamstrings", "glutes"},
        {"biceps", "triceps", "rear_delts"},
        {"calves"},
        {"core"}
    ]

    i = 0
    while remaining > 0:
        chosen = None

        # try priority muscle first (if it exists in library)
        if i < len(priority_order):
            chosen = {priority_order[i]}
        else:
            chosen = buckets[(i - len(priority_order)) % len(buckets)]

        added = add_accessory_for(chosen)
        if not added:
            # fallback: any accessory
            fallback = _pool(movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            else:
                break

        remaining -= 1
        i += 1

    return workout


# ---------- Back + Shoulders (Balanced) ----------

def build_back_shoulders_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)
    max_compounds = compound_limit()

    used = set()
    workout = []

    allowed = {"back", "shoulders", "rear_delts", "biceps", "triceps", "chest"}

    compound_sets = sets_for(goal, "compound")
    accessory_sets = sets_for(goal, "accessory")

    compound_reps = REP_RANGES[goal]["compound"]
    accessory_reps = REP_RANGES[goal]["accessory"]

    back_compounds = _pool(primary_set={"back"}, movement_type="compound")
    shoulder_compounds = _pool(primary_set={"shoulders"}, movement_type="compound")

    first = _pick_first(back_compounds, used) or _pick_first(shoulder_compounds, used)
    if first:
        workout.append({"name": first.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    if len(workout) < max_compounds:
        second = _pick_first(shoulder_compounds, used) or _pick_first(back_compounds, used)
        if second:
            workout.append({"name": second.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle):
        pool = _pool(primary_set={muscle}, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            return True
        return False

    order = []
    # emphasize back + shoulders first
    for m in ("back", "shoulders", "rear_delts"):
        order.append(m)

    # then priorities if they are upper
    for m in (primary_priority, secondary_priority):
        if m in allowed and m not in order:
            order.append(m)

    for m in ("biceps", "triceps", "chest"):
        if m not in order:
            order.append(m)

    i = 0
    while remaining > 0:
        muscle = order[i % len(order)]
        added = add_accessory_for(muscle)

        if not added:
            fallback = _pool(primary_set=allowed, movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            else:
                break

        remaining -= 1
        i += 1

    return workout


# ---------- Secondary + Accessories ----------

def build_secondary_accessories_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)

    used = set()
    workout = []

    accessory_sets = sets_for(goal, "accessory")
    accessory_reps = REP_RANGES[goal]["accessory"]

    # V1: accessory-focused day, 0–1 compounds max
    # If secondary is a big muscle, allow 1 compound, otherwise all accessories.
    allow_compound = secondary_priority in {"chest", "back", "shoulders", "quads", "hamstrings", "glutes"}
    if allow_compound:
        compound_sets = sets_for(goal, "compound")
        compound_reps = REP_RANGES[goal]["compound"]

        comp_pool = _pool(primary_set={secondary_priority}, movement_type="compound")
        first = _pick_first(comp_pool, used)
        if first:
            workout.append({"name": first.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle):
        pool = _pool(primary_set={muscle}, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            return True
        return False

    # Fill mostly secondary + a bit of core/weak points
    order = [secondary_priority]
    for m in ("core", "rear_delts", "calves"):
        if m not in order:
            order.append(m)

    i = 0
    while remaining > 0:
        muscle = order[i % len(order)]
        added = add_accessory_for(muscle)

        if not added:
            fallback = _pool(movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            else:
                break

        remaining -= 1
        i += 1

    return workout


# ---------- Secondary + Arms/Core ----------

def build_secondary_arms_core_workout(session_length, goal, primary_priority, secondary_priority):
    total_exercises = exercises_per_session(session_length)

    used = set()
    workout = []

    compound_sets = sets_for(goal, "compound")
    accessory_sets = sets_for(goal, "accessory")

    compound_reps = REP_RANGES[goal]["compound"]
    accessory_reps = REP_RANGES[goal]["accessory"]

    # 0–1 compound max, bias secondary
    allow_compound = secondary_priority in {"chest", "back", "shoulders"}
    if allow_compound:
        comp_pool = _pool(primary_set={secondary_priority}, movement_type="compound")
        first = _pick_first(comp_pool, used)
        if first:
            workout.append({"name": first.name, "sets": compound_sets, "reps": compound_reps, "type": "compound"})

    remaining = total_exercises - len(workout)

    def add_accessory_for(muscle):
        pool = _pool(primary_set={muscle}, movement_type="accessory")
        ex = _pick_first(pool, used)
        if ex:
            workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            return True
        return False

    # V1 arms are secondary-only, but this label explicitly wants arms/core mixed in.
    order = [secondary_priority, "biceps", "triceps", "core"]
    if secondary_priority == "back" and "rear_delts" not in order:
        order.insert(2, "rear_delts")

    i = 0
    while remaining > 0:
        muscle = order[i % len(order)]
        added = add_accessory_for(muscle)

        if not added:
            fallback = _pool(movement_type="accessory")
            ex = _pick_first(fallback, used)
            if ex:
                workout.append({"name": ex.name, "sets": accessory_sets, "reps": accessory_reps, "type": "accessory"})
            else:
                break

        remaining -= 1
        i += 1

    return workout