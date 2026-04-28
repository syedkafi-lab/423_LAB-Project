1. Procedural 3D Track
Implementation: The track is not a static model; it is generated mathematically every race using sine waves and random curves.
Location: build_track() function.
Line Numbers: L775 - L900
Logic:
Curves: Generated using append_curve() and append_s_turn() with random radii (L800-L815).
Hills: Generated using combined sine waves (math.sin) to create organic elevation changes (L830-L835).
Looping: The track segments wrap around using modulo arithmetic so the end connects to the start (L825).
2. Drift Physics
Implementation: Arcade-style lateral sliding when turning at high speeds.
Location: update_player_physics() function.
Line Numbers: L1565 - L1695 (Specifically L1645 - L1655)
Logic:
When speed_pct > 0.22 and steering input exists, a slip value is calculated based on the track curve and drift factor (L1648).
This slip is added to the player's X position independently of steering, causing the car to slide sideways (L1653).
Speed is bleeds off during drifts to balance the mechanic (L1654).
3. Object System (Tokens & Obstacles)
Implementation: Entities stored in lists, projected onto the screen, and checked for collision.
Location: build_track() (Generation), draw_world_entities() (Rendering), check_token_collisions() (Logic).
Line Numbers:
Generation: L855 (Tokens), L875 (Props).
Rendering: L1135 (draw_world_entities).
Collision: L1830 (check_token_collisions), L1845 (check_prop_collisions).
Logic:
Objects are stored with x, z, and kind properties.
During rendering, they are depth-sorted (entities.sort) to ensure correct overlap (L1125).
Collision uses Axis-Aligned Bounding Box (AABB) logic checking dz and dx thresholds (L1835).
4. Dual Camera System (TPP & FPP)
Implementation: A state variable switches camera offset and projection parameters.
Location: update_camera() and Input Handling.
Line Numbers:
Logic: L1785 (update_camera).
Toggle: L2430 (if k == "c":).
Logic:
TPP (Third-Person): Camera Y is set higher (CAMERA_HEIGHT + seg["y"]) and behind the car (L1819).
FPP (First-Person): Camera Y is lower (seg["y"] + 200.0) and depth is adjusted for a wider FOV (L1810).
The camera_mode variable dictates whether the player car sprite is drawn (only in TPP) (L1015).
5. 2D HUD
Implementation: Orthographic 2D drawing over the 3D scene.
Location: draw_hud() function.
Line Numbers: L1235 - L1270
Logic:
Uses quad() and draw_text() to render static UI elements.
Displays dynamic data: player["speed"] (L1255), race["laps"] (L1258), score["tokens"] (L1265).
Positioned using fixed screen coordinates (e.g., HEIGHT - 50) regardless of 3D camera movement.
6. Terrain Friction
Implementation: Speed penalty when lateral position exceeds road width.
Location: update_player_physics() function.
Line Numbers: L1680 - L1682
Logic:
Checks if abs(player["x"]) > 1.0: (assuming road width is ~1.8, this checks if off-road).
Applies OFFROAD_FRICTION (12.0) to reduce speed every frame (L1682).
This forces the player to steer back onto the track to maintain speed.
7. Turbo/Boost Zones
Implementation: Specific track segments that trigger acceleration bonuses.
Location: build_track() (Creation), check_in_boost() (Detection), update_player_physics() (Effect).
Line Numbers:
Creation: L895 (boost_zones.append).
Detection: L1770 (check_in_boost).
Effect: L1615 (if in_boost: accel += 80.0).
Logic:
Zones are ranges of Z-coordinates.
When player Z is within a zone, accel is increased significantly.
Active Boost (Mouse Click) is separate (L1617), adding BOOST_ACCEL_BONUS and overriding speed caps.
8. Animated HUD (Speedometer)
Implementation: A mechanical gauge drawn using geometric primitives with a rotating needle.
Location: draw_speedometer() function.
Line Numbers: L1275 - L1310
Logic:
Tick Marks: Drawn using a loop with trigonometric calculations for angles (L1290).
Needle: Angle calculated based on current speed (speed_disp / max_display) (L1295).
Rendering: Uses line() and quad() to draw the needle and center cap every frame, creating animation.
9. Leaderboard System
Implementation: Persistent storage of best times and post-race summary.
Location: draw_finish_overlay(), best_times dict, save_profile().
Line Numbers:
Display: L1395 (draw_finish_overlay).
Storage: L245 (best_times = {}), L2025 (save_profile).
Logic: L1995 (finalize_race).
Logic:
After race, race_frame (total time) is compared against best_times[level_name].
If faster, it updates the dictionary and saves to initial_d_profile.json.
The finish screen iterates through race["lap_times"] to display individual lap performance (L1435).
10. Mini-map Overlay
Implementation: 2D orthographic projection of the track path.
Location: build_minimap_points() and draw_minimap().
Line Numbers:
Generation: L905 (build_minimap_points).
Rendering: L1315 (draw_minimap).
Logic:
Generation: Iterates through all track segments, accumulates curve heading, and calculates X/Z coordinates relative to start (L910-L915).
Rendering: Scales these points to fit a fixed HUD box (L1325-L1335) and draws the player/AI positions as triangles/squares on top (L1345).
11. Dynamic Headlights
⚠️ Implementation Note: The provided main.py does not import or use GL_LIGHT0 or glEnable(GL_LIGHTING).
Actual Implementation: Visibility is simulated via the Day/Night Cycle color blending.
Location: update_atmosphere() and draw_sky_and_backdrop().
Line Numbers: L505 (Logic), L1035 (Rendering).
Logic:
Instead of dynamic light sources, the atmosphere["brightness"] value (L513) interpolates the color of the sky, road, and objects between "day" and "night" palettes (L1045).
Viva Tip: If asked, state: "While the feature list mentions GL_LIGHT0, this implementation simulates lighting conditions via vertex color interpolation based on time of day to maintain performance in immediate mode."
12. Skybox/Atmospheric Gradient
Implementation: Vertex-colored quads behind the track.
Location: draw_sky_and_backdrop() function.
Line Numbers: L1035 - L1075
Logic:
Uses gradient_quad() to draw a vertical color blend from horizon to top of screen (L1055).
Colors are dynamically lerped based on day_night_mix() (L1045).
Includes parallax scrolling for buildings/skyline based on player["speed"] (L1060).
13. Particle System
Implementation: List of dictionaries representing smoke/fire with velocity and life.
Location: spawn_drift_particles(), update_particles(), draw_particles().
Line Numbers:
Spawn: L1260 (spawn_drift_particles).
Update: L1865 (update_particles).
Draw: L1215 (draw_particles).
Logic:
Spawn: Creates particles with random vx, vy, and life when drifting or crashing (L1270).
Update: Moves particles by velocity and decreases life every frame (L1865-L1868).
Draw: Renders quads that fade out as life approaches 0 (L1225). Dead particles are removed from the list (L1870).
14. Day/Night Cycle
Implementation: Global timer affecting colors and visibility.
Location: update_atmosphere() and display().
Line Numbers:
Logic: L505 (update_atmosphere).
Rendering: L995 (display function clear color).
Logic:
Time: atmosphere["time"] increments every frame and wraps at 1.0 (L512).
Brightness: Mapped using a cosine wave to simulate sunrise/sunset smoothness (L513).
Effect: The mix value is passed to draw_sky_and_backdrop, draw_road, and draw_hud to darken colors as night falls (L1005).
