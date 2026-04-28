# INITIAL D: Code Architecture Map

The `main.py` file is large but highly structured. Use this map to locate the core systems:

| System | Line Range | Description |
| :--- | :--- | :--- |
| **Constants & Configs** | `L1 - L140` | Contains all tuning variables (physics, collision sizes, costs, and track length). |
| **Level Presets** | `L145 - L220` | Defines biome palettes, sky colors, and terrain generation seeds. |
| **Global State** | `L220 - L300` | Instantiates `player`, `race`, `score`, and `keybinds` dictionaries. |
| **Track Generation** | `L300 - L410` | The `build_track()` function uses Perlin Noise to generate curves and hills, and spawns props. |
| **Profile I/O** | `L410 - L540` | `load_profile()` and `save_profile()` for JSON-based progression saving. |
| **Collision Damage** | `L540 - L610` | `apply_collision_damage()` handles the math for crashing into props vs AI. |
| **Render: Sprites** | `L610 - L1030` | Functions for drawing the cars, trees, billboards, and world UI (`draw_car`, `draw_scenery_sprite`). |
| **Render: Core 3D** | `L1030 - L1360` | The heart of the graphics engine. `draw_3d_road()` performs the pseudo-3D scaling and paints the track. |
| **Particle Engine** | `L1360 - L1420` | `draw_particles()` and `spawn_drift_particles()` manage the tire smoke and fire arrays. |
| **HUD & UI** | `L1420 - L1750` | `draw_hud()`, `draw_speedometer()`, and the menu overlay systems. |
| **Physics Engine** | `L1750 - L2010` | `update_physics()` calculates acceleration, drifting slip, centrifugal cornering, and off-road penalties. |
| **Camera Logic** | `L2010 - L2050` | `update_camera()` perfectly locks the view based on `camera_mode`. |
| **AI Engine** | `L2050 - L2130` | `update_ai()` manages AI rubber-banding speeds and block-chance logic based on `difficulty_index`. |
| **State Machine** | `L2130 - L2330` | `update()` acts as the main tick router, calling `update_race()` during active gameplay. |
| **Input Handling** | `L2330 - L2490` | `keyboard()` and `special_keys()` handle WASD, menus, and the Crash state 'R' and 'L' binds. |
| **Initialization** | `L2500 - L2725` | `main()` boots up OpenGL via GLUT and registers display callbacks. |
