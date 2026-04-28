# ========================================================
# READ-ONLY REFERENCE MODULE
# This file contains extracted code for study purposes.
# The actual game runs entirely from main.py.
# ========================================================

def update_ai(dt):
    """
    Update AI opponent behavior.
    AI always tries to overtake player and blocks randomly.
    AI speed is relative to player speed.
    """
    for ai in opponents:
        old_z = ai["z"]
        seg_idx = int(ai["z"] / SEGMENT_LENGTH) % TOTAL_SEGMENTS
        seg = segments[seg_idx]
        ai["block_timer"] = max(0.0, ai["block_timer"] - dt)
        ai["block_cooldown"] = max(0.0, ai["block_cooldown"] - dt)

        player_progress = entity_progress_player()
        ai_progress = entity_progress_ai(ai)
        gap = player_progress - ai_progress
        ai_dz = (ai["z"] - player["z"] + TRACK_LENGTH) % TRACK_LENGTH
        player_speed = max(20.0, player["speed"])

        diff_mul = DIFFICULTY_PRESETS[difficulty_index][1]
        
        # Difficulty modifiers
        base_aggression = ai["aggression"] * diff_mul
        block_chance = 0.0
        if difficulty_index == 1: block_chance = 0.01
        elif difficulty_index >= 2: block_chance = 0.03
        
        # AI speed relative to player - always trying to catch up or beat player
        if gap > 0:
            # AI behind player - try to catch up
            desired_speed = player_speed * (1.0 + 0.01 * diff_mul + base_aggression * 0.04) + clamp(gap / TRACK_LENGTH, 0.0, 0.25) * 20.0
        else:
            # AI ahead of player - try to maintain lead
            desired_speed = player_speed * (0.98 + base_aggression * 0.03) + clamp(-gap / TRACK_LENGTH, 0.0, 0.2) * 10.0

        desired_speed += math.sin(world_time * 0.03 + ai["lane_bias"]) * 1.25 * diff_mul
        ai["speed"] += (desired_speed - ai["speed"]) * min(1.0, dt * 3.0)

        # Move forward
        ai["z"] = wrap_z(ai["z"] + ai["speed"] * 50.0 * dt)

        # Weave slightly
        ai["x"] += math.sin(ai["z"] * 0.0008 + ai["lane_bias"]) * dt * 0.12 * diff_mul
        ai["x"] += (ai["target_x"] - ai["x"]) * 0.04

        # Centrifugal force
        ai["x"] -= seg["curve"] * 0.018
        ai["x"] = clamp(ai["x"], -0.95, 0.95)

        # AGGRESSIVE BLOCKING - AI blocks player randomly when being overtaken
        if boost_active_timer > 0.0:
            ai["block_timer"] = 0.0  # Abort block if player is boosting

        if block_chance > 0.0 and gap < 0 and ai_dz < SEGMENT_LENGTH * 6.0 and player["speed"] > ai["speed"] - 2.5 and boost_active_timer <= 0.0:
            if ai["block_timer"] <= 0.0 and ai["block_cooldown"] <= 0.0 and random.random() < block_chance:
                ai["block_timer"] = random.uniform(1.0, 2.0)
                ai["block_cooldown"] = random.uniform(5.0, 10.0)
                # Move into player's lane to block
                ai["target_x"] = clamp(player["x"] + random.uniform(-0.35, 0.35), -0.9, 0.9)
        elif gap > 0:
            # AI behind player tries to choose passing lanes
            if abs(ai["x"] - player["x"]) < 0.18:
                ai["target_x"] = clamp(player["x"] + (-0.35 if ai["x"] >= player["x"] else 0.35), -0.9, 0.9)
            elif ai["block_timer"] <= 0.0:
                ai["target_x"] = clamp(ai["lane_bias"], -0.85, 0.85)

        if ai["block_timer"] > 0.0:
            # Actively block during block timer
            ai["target_x"] = clamp(player["x"] + math.sin(world_time * 0.05 + ai["aggression"]) * 0.1, -0.9, 0.9)

        diff_mul = DIFFICULTY_PRESETS[difficulty_index][1]
        ai["speed"] = clamp(ai["speed"], 25.0 * diff_mul, 50.0 * diff_mul)

        # Lap counting
        if old_z > ai["z"]:
            ai["lap"] += 1

        # Overtake detection
        if old_z > player["z"] and ai["z"] < player["z"]:
            score["overtakes"] += 1

def check_ai_collisions():
    """Check player collision with AI - triggers respawn prompt."""
    global respawn_prompt_timer, last_collision_source

    if respawn_invuln_timer > 0.0 or game_state == "crash":
        return

    for ai in opponents:
        dz = (ai["z"] - player["z"] + TRACK_LENGTH) % TRACK_LENGTH
        if dz < SEGMENT_LENGTH * COLLISION_AI_DZ and abs(ai["x"] - player["x"]) < COLLISION_AI_DX:
            apply_collision_damage("ai", player["speed"])
            
            # SPAWN FIERY CRASH PARTICLES
            base_x = WIDTH * 0.5 + player["x"] * 140.0
            base_y = 70.0 if camera_mode == "tpp" else 55.0
            for _ in range(15):
                particles.append({
                    "x": base_x + random.uniform(-40.0, 40.0),
                    "y": base_y + random.uniform(-20.0, 20.0),
                    "vx": random.uniform(-60.0, 60.0),
                    "vy": random.uniform(10.0, 70.0),
                    "s": random.uniform(6.0, 18.0),
                    "life": random.uniform(0.4, 0.9),
                    "type": "fire"
                })

            if game_state != "crash":
                respawn_prompt_timer = RESPAWN_PROMPT_DURATION
                last_collision_source = "ai"
                show_banner("CONTACT! LEFT CLICK TO RESPAWN (50 PTS)")
            break

