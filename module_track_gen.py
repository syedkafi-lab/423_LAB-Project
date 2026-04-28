# ========================================================
# READ-ONLY REFERENCE MODULE
# This file contains extracted code for study purposes.
# The actual game runs entirely from main.py.
# ========================================================

def build_track():
    """Generate procedural track with curves, hills, and objects."""
    global segments, tokens, props, opponents, boost_zones, particles
    global TOTAL_SEGMENTS, TRACK_LENGTH

    preset = LEVEL_PRESETS[level_index]
    seed = preset[1]
    curve_scale = preset[2]
    hill_scale = preset[3]
    rng = random.Random(seed)

    segments = []
    tokens = []
    props = []
    opponents = []
    boost_zones = []
    particles = []

    def append_segment(curve_value):
        i = len(segments)
        segments.append({
            "z": i * SEGMENT_LENGTH,
            "curve": curve_value,
            "y": 0.0,
            "color_light": (i % 2 == 0),
        })

    def append_straight(count):
        for _ in range(count):
            append_segment(0.0)

    def append_curve(enter_count, hold_count, exit_count, curve_value):
        for j in range(enter_count):
            t = j / max(1, enter_count)
            append_segment(curve_value * (t * t))
        for _ in range(hold_count):
            append_segment(curve_value)
        for j in range(exit_count):
            t = j / max(1, exit_count)
            append_segment(curve_value * (1.0 - (1.0 - t) * (1.0 - t)))

    def append_s_turn(curve_value):
        enter = int(rng.uniform(10, 16))
        hold = int(rng.uniform(14, 28))
        exit_count = int(rng.uniform(10, 16))
        append_curve(enter, hold, exit_count, curve_value)
        append_curve(enter, int(hold * 0.95), exit_count, -curve_value * 1.05)

    def append_hard_turn(direction):
        """Create a sustained hard left/right corner block."""
        hard_curve = (0.0135 + rng.random() * 0.0065) * curve_scale * direction
        append_curve(
            int(rng.uniform(6, 10)),    # quick turn-in
            int(rng.uniform(30, 50)),   # long hard hold
            int(rng.uniform(8, 12)),    # short unwind
            hard_curve,
        )

    # Build guaranteed alternating left/right corner sections to avoid straight-only tracks.
    num_sections = 34
    direction = 1.0
    append_straight(8)
    for section in range(num_sections):
        if section % 2 == 1:
            direction *= -1.0

        pattern = section % 4
        if pattern in (0, 1):
            # Most sections are hard commits: strong right/left corners.
            append_hard_turn(direction)
        elif pattern == 2:
            # Very strong chicane to force correction drift.
            base_curve = (0.010 + rng.random() * 0.006) * curve_scale * direction
            append_s_turn(base_curve * 1.9)
        else:
            # Occasional medium corner to vary rhythm.
            base_curve = (0.008 + rng.random() * 0.005) * curve_scale * direction
            append_curve(
                int(rng.uniform(8, 12)),
                int(rng.uniform(20, 32)),
                int(rng.uniform(8, 12)),
                base_curve * 1.35,
            )

        append_straight(int(rng.uniform(1, 3)))
    append_straight(8)

    TOTAL_SEGMENTS = len(segments)
    TRACK_LENGTH = TOTAL_SEGMENTS * SEGMENT_LENGTH

    # Generate hills using combined sine waves
    for i in range(TOTAL_SEGMENTS):
        wave1 = math.sin((i / TOTAL_SEGMENTS) * math.pi * 2)
        wave2 = math.sin((i / TOTAL_SEGMENTS) * math.pi * 4) * 0.5
        wave3 = math.sin(i * 0.03) * 0.3
        segments[i]["y"] = (wave1 + wave2 + wave3) * hill_scale * 100.0
        segments[i]["z"] = i * SEGMENT_LENGTH

    # Place tokens in clusters along the track - LARGER TOKENS
    token_clusters = 10
    tokens_per_cluster = NUM_TOKENS // token_clusters
    for g in range(token_clusters):
        start = int((TOTAL_SEGMENTS / token_clusters) * g) + rng.randint(8, 25)
        x_off = rng.uniform(-0.65, 0.65)
        for j in range(tokens_per_cluster):
            seg_idx = (start + j * 3) % TOTAL_SEGMENTS
            tokens.append({
                "z": seg_idx * SEGMENT_LENGTH + SEGMENT_LENGTH * 0.5,
                "x": x_off + rng.uniform(-0.1, 0.1),
                "taken": False,
                "anim_offset": rng.random() * math.pi * 2,
            })

    # Place props (MORE TREES AND BUSHES on track sides)
    prop_types = ["tree", "bush", "tree", "bush", "sign", "rock", "building"]
    for i in range(NUM_PROPS):
        seg_idx = rng.randint(0, TOTAL_SEGMENTS - 1)
        side = rng.choice([-1, 1])
        # 70% vegetation (trees and bushes), 30% other props
        is_vegetation = rng.random() < 0.70
        if is_vegetation:
            kind = 0 if rng.random() < 0.55 else 1  # tree or bush
        else:
            kind = rng.randint(2, 6)
        props.append({
            "z": seg_idx * SEGMENT_LENGTH + SEGMENT_LENGTH * 0.5,
            "x": side * (1.5 + rng.uniform(0.0, 0.8)),  # Wider placement for wider track
            "kind": kind,
            "kind_name": prop_types[kind],
            "collidable": kind >= 2 and side > 0 and rng.random() < 0.28,
        })

    # Create AI opponents
    diff_mul = DIFFICULTY_PRESETS[difficulty_index][1]
    for i in range(ai_count):
        opponents.append({
            "z": (i + 1) * (TRACK_LENGTH / (ai_count + 2)),
            "x": rng.uniform(-0.6, 0.6),
            "speed": (35.0 + rng.uniform(-5, 9)) * diff_mul,
            "color": (
                rng.random() * 0.6 + 0.3,
                rng.random() * 0.5 + 0.2,
                rng.random() * 0.5 + 0.2,
            ),
            "target_x": rng.uniform(-0.5, 0.5),
            "lap": 0,
            "aggression": rng.uniform(0.3, 0.8),
            "block_timer": 0.0,
            "block_cooldown": rng.uniform(0.5, 2.0),
            "lane_bias": rng.uniform(-0.7, 0.7),
        })

    # Create boost zones (rare, spaced evenly, and never at z=0 start line)
    spacing = TOTAL_SEGMENTS // max(1, NUM_BOOST_ZONES)
    for i in range(NUM_BOOST_ZONES):
        start = (100 + i * spacing) * SEGMENT_LENGTH
        end = start + SEGMENT_LENGTH * rng.uniform(2.0, 4.0)
        boost_zones.append((start, end))

