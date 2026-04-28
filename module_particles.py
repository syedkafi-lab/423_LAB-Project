# ========================================================
# READ-ONLY REFERENCE MODULE
# This file contains extracted code for study purposes.
# The actual game runs entirely from main.py.
# ========================================================

def draw_particles():
    """
    Particle System - Tire smoke during drifts.
    Particles are drawn last to appear over car and road.
    """
    palette = current_palette()
    mix = day_night_mix()

    # Background color for smoke blending
    road_key = "road1"
    road = palette.get(road_key, (0.5, 0.5, 0.5))
    road = lerp_color((road[0] * 0.5, road[1] * 0.5, road[2] * 0.55), road, mix)

    fresh_smoke = (0.65, 0.65, 0.68)

    for puff in particles:
        s = puff["s"]
        fade = clamp(puff["life"] / 0.7, 0.0, 1.0)
        
        if puff.get("type") == "fire":
            if fade > 0.6:
                col = (1.0, 0.9, 0.1)  # Yellow
            elif fade > 0.3:
                col = (0.9, 0.3, 0.05) # Orange/Red
            else:
                col = (0.5, 0.1, 0.05) # Dark red
            col = lerp_color(road, col, clamp(fade * 1.5, 0.0, 1.0))
        else:
            col = lerp_color(road, fresh_smoke, fade * 0.8)
            
        quad(puff["x"] - s, puff["y"] - s * 0.75, puff["x"] + s, puff["y"] + s * 0.75, col)

def spawn_drift_particles(lateral_delta):
    """
    Spawn tire smoke particles during drifts.
    Triggered when speed > 35 and lateral movement detected.
    """
    if player["speed"] <= 28.0 or abs(lateral_delta) <= 0.01:
        return

    global drift_combo, drift_score, max_drift_combo

    base_x = WIDTH * 0.5 + player["x"] * 140.0
    base_y = 70.0 if camera_mode == "tpp" else 55.0
    slide_push = clamp(lateral_delta * -450.0, -40.0, 40.0)

    # Increase drift combo
    drift_combo += 1
    drift_score += drift_combo * 14
    max_drift_combo = max(max_drift_combo, drift_combo)

    for side in (-1.0, 1.0):
        particles.append({
            "x": base_x + side * 28.0 + random.uniform(-8.0, 8.0),
            "y": base_y + random.uniform(-4.0, 8.0),
            "vx": slide_push + random.uniform(-16.0, 16.0),
            "vy": random.uniform(20.0, 38.0),
            "s": random.uniform(2.5, 5.0),
            "life": random.uniform(0.35, 0.75),
        })

