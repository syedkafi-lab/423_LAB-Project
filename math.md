2️⃣ Mathematical Logics & Calculations
1. Perspective Projection Math (The Core 3D Illusion)
Logic: Simulates how the human eye perceives depth. $Scale \propto \frac{1}{Distance}$.
Formula: screen_scale = focal_length / (world_z - camera_z)
Feature: Makes the road narrow at the horizon and wide at the bottom.
Code Location: L740 - L750 (project function)
scale = camera["depth"] / relative_z
sx = (WIDTH * 0.5) + scale * (world_x ...)
2. Trigonometry (Sine & Cosine)
Logic: Periodic functions used for waves, circles, and cycles.
Features:
Track Hills: Combined sine waves create organic terrain.
Code: L830 - L835
wave1 = math.sin((i / TOTAL_SEGMENTS) * math.pi * 2)
segments[i]["y"] = (wave1 + wave2 + wave3) * hill_scale
Day/Night Cycle: Cosine wave maps time to brightness.
Code: L513
brightness = (math.cos(atmosphere["time"] * 2.0 * math.pi) + 1.0) * 0.5
Circle Drawing: Converting polar coordinates to Cartesian.
Code: L568 - L573
x1 = cx + math.cos(a1) * radius
AI Weaving: Sine wave makes AI move side-to-side.
Code: L1745
ai["x"] += math.sin(ai["z"] * 0.0008...)
3. Linear Interpolation (Lerp)
Logic: Finding a value between two points based on a factor $t$ ($0.0 \to 1.0$). Formula: $V = V_{start} + (V_{end} - V_{start}) * t$.
Features:
Day/Night Color Blending: Smoothly transitions sky colors.
Code: L490 - L495 (lerp_color function)
c1[0] + (c2[0] - c1[0]) * t
AI Speed Smoothing: Prevents AI from teleporting speeds; accelerates smoothly.
Code: L1730
ai["speed"] += (desired_speed - ai["speed"]) * min(1.0, dt * 3.0)
Camera Follow: Smooths camera movement behind the player.
Code: L1815
camera["x"] += (target_x - camera["x"]) * (0.25 + speed_pct...)
4. Vector Arithmetic (Physics Movement)
Logic: Updating position based on velocity and time ($P_{new} = P_{old} + Velocity \times \Delta Time$).
Features:
Player Movement: Updating Z (forward) and X (lateral).
Code: L1690
player["z"] = wrap_z(player["z"] + player["speed"] * 60.0 * dt)
Particle Physics: Updating particle position based on velocity vector.
Code: L1865 - L1866
puff["x"] += puff["vx"] * dt
puff["y"] += puff["vy"] * dt
Centrifugal Force: Pushing car outward on curves.
Code: L1675
centrifugal = seg["curve"] * player["speed"] * CENTRIFUGAL_FACTOR...
5. Modulo Arithmetic (Wrapping)
Logic: Ensuring values stay within a fixed range (Looping).
Features:
Track Looping: When car passes finish line, Z resets to 0 without jumping.
Code: L470 - L476 (wrap_z function)
while z >= TRACK_LENGTH: z -= TRACK_LENGTH
Segment Indexing: Getting the correct segment array index regardless of lap count.
Code: L755
return int((world_z % TRACK_LENGTH) / SEGMENT_LENGTH) % TOTAL_SEGMENTS
Day/Night Cycle: Time resets after 1.0.
Code: L512
atmosphere["time"] = (atmosphere["time"] + dt * 0.015) % 1.0
6. Collision Detection (AABB Logic)
Logic: Axis-Aligned Bounding Box. Checks if two rectangles overlap on X and Z axes.
Features:
Token Collection: Checks if player overlaps token coordinates.
Code: L1835 - L1837
if dz < SEGMENT_LENGTH * COLLISION_TOKEN_DZ and abs(t["x"] - player["x"]) < COLLISION_TOKEN_DX
Prop/AI Collision: Similar logic for obstacles.
Code: L1850 & L1860
7. Probability & Randomization
Logic: Using random numbers to generate variety.
Features:
Track Generation: Random curve lengths and hill heights.
Code: L800 - L810 (rng.uniform, rng.randint)
AI Blocking: Random chance to swerve into player lane.
Code: L1755
if ... random.random() < block_chance:
Particle Spread: Random velocity for smoke/fire.
Code: L1270 (random.uniform(-16.0, 16.0))
8. Gear Ratio & Acceleration Curves
Logic: Non-linear acceleration (harder to accelerate at higher speeds).
Features:
Physics Engine: Reduces base_accel as speed_mph increases.
Code Location: L1600 - L1620
Logic:
if speed_mph < 10.0: base_accel = 10.0 / 3.0
elif speed_mph < 100.0: base_accel = 3.75 / 3.0
# ... decreases as speed goes up
9. Rank Calculation Algorithm
Logic: Sorting-free position detection by counting opponents ahead.
Features:
HUD Position Display: Shows 1st, 2nd, 3rd...
Code Location: L1920 - L1930 (player_position function)
Logic:
ahead = 1
for ai in opponents:
    if ai_progress > player_progress:
        ahead += 1
return ahead
10. Delta Time (dt) Integration
Logic: Making movement independent of frame rate. $Distance = Speed \times \Delta Time$.
Features:
Universal Physics: Ensures car moves same speed on 30FPS vs 144FPS monitors.
Code Location: L1575 (dt = now - last_time)
Usage: Used in L1690 (player["speed"] * 60.0 * dt), L1865 (Particles), L1730 (AI).
