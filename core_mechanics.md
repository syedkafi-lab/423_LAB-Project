# INITIAL D: Core Mechanics (Targeted Comments)

The following sections highlight the most complex and critical systems in the game with detailed, targeted comments explaining how they function.

## 1. The Physics Engine (`update_physics`)
This function handles the math for driving, drifting, and environmental friction.
```python
# [ACCELERATION LOGIC]
if in_boost:
    accel += 80.0  # Massive raw acceleration force added when boost is active.
if boost_active_timer > 0.0:
    accel += BOOST_ACCEL_BONUS # Further scaling logic for boost.

# Applying throttle vs braking via delta-time.
if controls["up"]:
    throttle_ramp = min(1.0, throttle_ramp + dt * 0.9)
    player["speed"] += accel * (1.0 / 60.0) # Scale based on 60 FPS fixed target.
elif controls["down"]:
    throttle_ramp = max(0.0, throttle_ramp - dt * 2.5)
    player["speed"] -= brake * (1.0 / 60.0)
else:
    throttle_ramp = max(0.0, throttle_ramp - dt * 1.6)
    player["speed"] -= friction * (1.0 / 60.0) # Apply rolling resistance.

# [STEERING & DRIFT LOGIC]
# We cap the speed_pct at 1.0 to ensure massive boost speeds don't multiply steering sensitivity out of control.
speed_pct = clamp(player["speed"] / player["max_speed"], 0.0, 1.0)
turn_input = 0.0

if controls["left"]:
    turn_input -= 1.0
    player["x"] -= steer * dt * (0.5 + speed_pct) # Steering becomes sharper at high speeds.

# If steering at high speeds, introduce lateral slide (drifting)
if abs(turn_input) > 0.0 and speed_pct > 0.22:
    drift_strength = clamp((speed_pct - 0.22) / 0.78, 0.0, 1.0)
    # The slip calculates how hard the car is sliding based on the road's current curve.
    slip = turn_input * DRIFT_FACTOR * (0.7 + abs(seg["curve"]) * 135.0)
    
    if boost_active_timer > 0.0:
        slip *= 0.05  # Negate slip during boost for superhuman grip.
        
    player["x"] += slip * dt * drift_strength
    player["speed"] -= 6.0 * drift_strength * dt # Bleed off speed while drifting.

# [CENTRIFUGAL FORCE]
# Pushes the car to the outside of curves based on speed.
centrifugal = seg["curve"] * player["speed"] * CENTRIFUGAL_FACTOR * (0.7 + speed_pct * 0.7)
if boost_active_timer > 0.0:
    centrifugal *= 0.02  # Negate centrifugal force during boost.
player["x"] -= centrifugal * dt
```

## 2. Dynamic AI (`update_ai`)
This algorithm ensures opponents provide a challenge without being impossible, scaling strictly via the difficulty index.
```python
diff_mul = DIFFICULTY_PRESETS[difficulty_index][1] # Pulls 0.75, 1.0, 1.25, or 1.45 based on difficulty.

# AI aggressiveness and block chance scale with difficulty.
base_aggression = ai["aggression"] * diff_mul
block_chance = 0.0
if difficulty_index == 1: block_chance = 0.01   # Normal Mode
elif difficulty_index >= 2: block_chance = 0.03 # Hard/Expert Mode

# [RUBBER-BANDING SPEED CALCULATION]
if gap > 0:
    # If AI is behind the player, heavily increase desired speed to catch up.
    desired_speed = player_speed * (1.0 + 0.01 * diff_mul + base_aggression * 0.04) + clamp(gap / TRACK_LENGTH, 0.0, 0.25) * 20.0
else:
    # If AI is ahead, lower speed to maintain a fair lead.
    desired_speed = player_speed * (0.98 + base_aggression * 0.03) + clamp(-gap / TRACK_LENGTH, 0.0, 0.2) * 10.0

# Interpolate current speed to desired speed smoothly.
ai["speed"] += (desired_speed - ai["speed"]) * min(1.0, dt * 3.0)

# Weave slightly back and forth within the lane.
ai["x"] += math.sin(ai["z"] * 0.0008 + ai["lane_bias"]) * dt * 0.12 * diff_mul

# [AGGRESSIVE BLOCKING]
if boost_active_timer > 0.0:
    ai["block_timer"] = 0.0  # AI aborts any block if player activates boost (fear mechanic).

# If player is overtaking (gap < 0), check random chance to swerve into their lane to block them.
if block_chance > 0.0 and gap < 0 and ai_dz < SEGMENT_LENGTH * 6.0 and player["speed"] > ai["speed"] - 2.5 and boost_active_timer <= 0.0:
    if ai["block_timer"] <= 0.0 and ai["block_cooldown"] <= 0.0 and random.random() < block_chance:
        ai["block_timer"] = random.uniform(1.0, 2.0)
        ai["block_cooldown"] = random.uniform(5.0, 10.0)
        # Force the AI's target X coordinate directly into the player's X coordinate!
        ai["target_x"] = clamp(player["x"] + random.uniform(-0.35, 0.35), -0.9, 0.9)
```

## 3. Pseudo-3D Renderer (`draw_3d_road`)
The system maps 2D arrays to 3D perspective by adjusting rendering scales down the horizon.
```python
# Project the segment's Z coordinate to Y (screen vertical)
screen_y = CAMERA_HEIGHT / max(1.0, z_dist) * ROAD_PROJECTION_SCALE
screen_y = HEIGHT * 0.5 + screen_y * (1.0 - CAMERA_DEPTH)

# Project track width scaling based on distance
screen_w = (ROAD_WIDTH / max(1.0, z_dist)) * ROAD_PROJECTION_SCALE * 1.5

# Map camera X offset (so the player can move left/right on track)
screen_x = WIDTH * 0.5 - (player_x * screen_w * 0.5)

# Factor in track curves
dx += curve * (1.0 / max(1.0, z_dist)) * CURVE_PROJECTION_SCALE
screen_x += dx * ROAD_PROJECTION_SCALE

# Apply Hill Heights (Y-offset)
hill_y = hill * (100.0 / max(1.0, z_dist)) * ROAD_PROJECTION_SCALE * 0.005
screen_y -= hill_y + camera_y_bob
```
