""" # [HEADER] Game title and description docstring
INITIAL D - COMPLETE EDITION (Pico World Race Style) # [HEADER] Style definition
===================================================== # [HEADER] Visual separator
A complete OutRun-style pseudo-3D racer using strictly PyOpenGL immediate mode. # [HEADER] Engine description
Implements all required features for CSE423 Project. # [HEADER] Project requirement note

Team Members: # [HEADER] Team section start
- SAYED KAFI (23101135): Procedural Track, Drift Physics, Objects, Dual Camera, HUD # [HEADER] Member 1 contributions
- MD. MEHEDI HASAN TAMIM (23101370): Terrain Friction, Turbo Zones, Animated HUD, Leaderboard, Mini-map # [HEADER] Member 2 contributions
- MD ABDULLAH AL HASSAN (23101455): Dynamic Headlights, Skybox, Particle System, Day/Night Cycle # [HEADER] Member 3 contributions

ENHANCED FEATURES: # [HEADER] Feature list start
- Larger collectibles with counter display # [HEADER] Feature detail
- Boost system (20 points, left mouse click) # [HEADER] Feature detail
- Respawn system (50 points after collision) # [HEADER] Feature detail
- Blue flame boost animation (TPP & FPP) # [HEADER] Feature detail
- Full-screen boost speed effects # [HEADER] Feature detail
- Aggressive AI that blocks and overtakes # [HEADER] Feature detail
- More trees and bushes on track sides # [HEADER] Feature detail
- Wider track (ROAD_WIDTH = 1.8) # [HEADER] Feature detail
- Position numbers on minimap for all cars # [HEADER] Feature detail
- Checkered finish line (black/white) # [HEADER] Feature detail
- Extended race time (1min 30sec target) # [HEADER] Feature detail
- AI speed relative to player performance # [HEADER] Feature detail
- Fixed HUD layout (no overlapping elements) # [HEADER] Feature detail
""" # [HEADER] Docstring end

import json # [IMPORTS] JSON handling for profiles
import math # [IMPORTS] Math operations for physics
import os # [IMPORTS] Operating system interface
import random # [IMPORTS] Random number generation
import sys # [IMPORTS] System specific parameters
import time # [IMPORTS] Time tracking for loops

# STRICT OpenGL COMPLIANCE: Only allowed functions from STRICT_OPENGL_COMPLIANCE.md # [IMPORTS] Compliance note
from OpenGL.GL import ( # [IMPORTS] OpenGL GL module start
    GL_COLOR_BUFFER_BIT, # [IMPORTS] Clear buffer flag
    GL_LINES, # [IMPORTS] Line primitive type
    GL_MODELVIEW, # [IMPORTS] Modelview matrix mode
    GL_PROJECTION, # [IMPORTS] Projection matrix mode
    GL_QUADS, # [IMPORTS] Quad primitive type
    glBegin, # [IMPORTS] Begin drawing primitive
    glClear, # [IMPORTS] Clear buffers
    glClearColor, # [IMPORTS] Set clear color
    glColor3f, # [IMPORTS] Set color value
    glEnd, # [IMPORTS] End drawing primitive
    glLineWidth, # [IMPORTS] Set line width
    glLoadIdentity, # [IMPORTS] Load identity matrix
    glMatrixMode, # [IMPORTS] Set matrix mode
    glOrtho, # [IMPORTS] Set orthographic projection
    glVertex2f, # [IMPORTS] Define 2D vertex
) # [IMPORTS] OpenGL GL module end
from OpenGL.GLUT import ( # [IMPORTS] OpenGL GLUT module start
    GLUT_DOUBLE, # [IMPORTS] Double buffering flag
    GLUT_KEY_DOWN, # [IMPORTS] Special key down
    GLUT_KEY_LEFT, # [IMPORTS] Special key left
    GLUT_KEY_RIGHT, # [IMPORTS] Special key right
    GLUT_KEY_UP, # [IMPORTS] Special key up
    GLUT_LEFT_BUTTON, # [IMPORTS] Mouse left button
    GLUT_DOWN, # [IMPORTS] Mouse button state down
    GLUT_RGBA, # [IMPORTS] Color mode RGBA
    glutCreateWindow, # [IMPORTS] Create window function
    glutDisplayFunc, # [IMPORTS] Set display callback
    glutIdleFunc, # [IMPORTS] Set idle callback
    glutInit, # [IMPORTS] Initialize GLUT
    glutInitDisplayMode, # [IMPORTS] Init display mode
    glutInitWindowPosition, # [IMPORTS] Init window position
    glutInitWindowSize, # [IMPORTS] Init window size
    glutKeyboardFunc, # [IMPORTS] Set keyboard callback
    glutMainLoop, # [IMPORTS] Start main loop
    glutMouseFunc, # [IMPORTS] Set mouse callback
    glutPostRedisplay, # [IMPORTS] Trigger redisplay
    glutSpecialFunc, # [IMPORTS] Set special key callback
    glutSwapBuffers, # [IMPORTS] Swap buffers
) # [IMPORTS] OpenGL GLUT module end

# ============================================================================= # [SECTION] Separator
# CONSTANTS # [SECTION] Constants section start
# ============================================================================= # [SECTION] Separator

WIDTH = 1024 # [CONSTANTS] Window width in pixels
HEIGHT = 768 # [CONSTANTS] Window height in pixels
TITLE = b"INITIAL D - COMPLETE EDITION" # [CONSTANTS] Window title string

# Track geometry - WIDER TRACK # [CONSTANTS] Track config comment
SEGMENT_LENGTH = 200.0 # [CONSTANTS] Length of each track segment
ROAD_WIDTH = 1.8  # Increased from 1.5 for wider track # [CONSTANTS] Road width value
DRAW_DISTANCE = 250 # [CONSTANTS] Number of segments to draw
TOTAL_SEGMENTS = 2000 # [CONSTANTS] Total segments in track loop
TRACK_LENGTH = SEGMENT_LENGTH * TOTAL_SEGMENTS # [CONSTANTS] Calculate total track length

# Camera # [CONSTANTS] Camera config comment
CAMERA_HEIGHT = 480.0 # [CONSTANTS] Base camera height
CAMERA_DEPTH = 0.84 # [CONSTANTS] Camera depth factor
ROAD_PROJECTION_SCALE = WIDTH * 230.0 # [CONSTANTS] Scale factor for road projection
CURVE_PROJECTION_SCALE = 1.7 # [CONSTANTS] Scale factor for curve projection

# Physics - Arcade style with drift emphasis # [CONSTANTS] Physics config comment
MAX_SPEED = 53.0 # [CONSTANTS] Maximum normal speed
ACCEL_RATE = 15.0 # [CONSTANTS] Acceleration rate
BRAKE_RATE = 20.0 # [CONSTANTS] Braking rate
FRICTION_RATE = 4.0 # [CONSTANTS] Rolling friction rate
OFFROAD_FRICTION = 12.0 # [CONSTANTS] Off-road friction penalty
STEER_STRENGTH = 2.0 # [CONSTANTS] Steering sensitivity
CENTRIFUGAL_FACTOR = 0.52 # [CONSTANTS] Curve force factor
DRIFT_FACTOR = 1.15 # [CONSTANTS] Drift slip factor

# Game rules # [CONSTANTS] Rules config comment
NUM_LAPS = 5 # [CONSTANTS] Laps per race
NUM_AI = 8 # [CONSTANTS] Number of AI opponents
NUM_TOKENS = 250 # [CONSTANTS] Total tokens on track
NUM_PROPS = 280  # Increased for more vegetation # [CONSTANTS] Prop count
NUM_BOOST_ZONES = 8 # [CONSTANTS] Boost zone count
RACE_TARGET_SECONDS = 60.0  # 1min target # [CONSTANTS] Target time

# Spendable point abilities # [CONSTANTS] Abilities config comment
BOOST_COST = 10 # [CONSTANTS] Token cost for boost
RESPAWN_COST = 30 # [CONSTANTS] Token cost for respawn
BOOST_DURATION = 5.0 # [CONSTANTS] Boost duration seconds
BOOST_ACCEL_BONUS = 250.0 # [CONSTANTS] Boost acceleration bonus
BOOST_SPEED_CAP = 265.0 # [CONSTANTS] Boost speed cap
RESPAWN_PROMPT_DURATION = 2.5 # [CONSTANTS] Respawn prompt time
RESPAWN_INVULN_DURATION = 1.2 # [CONSTANTS] Respawn invulnerability time

# Collision detection # [CONSTANTS] Collision config comment
COLLISION_TOKEN_DZ = 0.8 # [CONSTANTS] Token collision depth
COLLISION_TOKEN_DX = 0.45 # [CONSTANTS] Token collision width
COLLISION_PROP_DZ = 0.6 # [CONSTANTS] Prop collision depth
COLLISION_PROP_DX = 0.25 # [CONSTANTS] Prop collision width
COLLISION_AI_DZ = 0.6 # [CONSTANTS] AI collision depth
COLLISION_AI_DX = 0.28 # [CONSTANTS] AI collision width
CRASH_SPEED_THRESHOLD = 50.0 # [CONSTANTS] Speed threshold for crash
DAMAGE_FROM_PROP = 18.0 # [CONSTANTS] Damage from props
DAMAGE_FROM_AI = 12.0 # [CONSTANTS] Damage from AI
MAX_DAMAGE = 100.0 # [CONSTANTS] Max damage before crash

# Timekeeping # [CONSTANTS] Time config comment
HOLD_TIMEOUT = 0.15 # [CONSTANTS] Input hold timeout
FPS_TARGET = 60 # [CONSTANTS] Target frames per second
DT_MAX = 0.05 # [CONSTANTS] Max delta time

# Profile persistence # [CONSTANTS] Profile config comment
PROFILE_FILE = "initial_d_profile.json" # [CONSTANTS] Profile filename
BASE_UNLOCK_TOKENS = 12 # [CONSTANTS] Tokens to unlock base

# Level presets: (name, seed, curve_scale, hill_scale, atmosphere_type) # [CONSTANTS] Level Presets
LEVEL_PRESETS = [ # [CONSTANTS] Level list start
    ("CITY",       1,  1.00, 0.50, "urban"), # [CONSTANTS] City level config
    ("DESERT",     4,  0.80, 0.30, "hot"), # [CONSTANTS] Desert level config
    ("MOUNTAIN",   8,  1.20, 1.20, "cool"), # [CONSTANTS] Mountain level config
    ("COASTAL",   13,  1.10, 0.70, "breeze"), # [CONSTANTS] Coastal level config
    ("FOREST",    17,  0.90, 0.80, "nature"), # [CONSTANTS] Forest level config
    ("CANYON",    22,  1.40, 1.00, "dramatic"), # [CONSTANTS] Canyon level config
] # [CONSTANTS] Level list end

# Difficulty presets # [CONSTANTS] Difficulty config comment
DIFFICULTY_PRESETS = [ # [CONSTANTS] Difficulty list start
    ("EASY",   0.75), # [CONSTANTS] Easy difficulty multiplier
    ("NORMAL", 1.00), # [CONSTANTS] Normal difficulty multiplier
    ("HARD",   1.25), # [CONSTANTS] Hard difficulty multiplier
    ("EXPERT", 1.45), # [CONSTANTS] Expert difficulty multiplier
] # [CONSTANTS] Difficulty list end

# Color palettes per location (Pico World Race style - vibrant, simplified) # [CONSTANTS] Palette comment
LOCATION_PALETTES = { # [CONSTANTS] Palette dictionary start
    "CITY": { # [CONSTANTS] City palette start
        "sky_day": (0.3, 0.5, 0.95), "sky_night": (0.05, 0.05, 0.2), # [CONSTANTS] Sky colors
        "grass1": (0.2, 0.8, 0.2), "grass2": (0.1, 0.7, 0.1), # [CONSTANTS] Grass colors
        "road1": (0.4, 0.4, 0.45), "road2": (0.3, 0.3, 0.35), # [CONSTANTS] Road colors
        "skyline": (0.2, 0.2, 0.35), "building": (0.3, 0.3, 0.45), # [CONSTANTS] Building colors
        "rumble_l": (0.95, 0.95, 0.95), "rumble_d": (0.9, 0.1, 0.1), # [CONSTANTS] Rumble colors
        "boost": (0.1, 0.9, 0.95), "token": (0.95, 0.9, 0.1), # [CONSTANTS] Effect colors
    }, # [CONSTANTS] City palette end
    "DESERT": { # [CONSTANTS] Desert palette start
        "sky_day": (0.95, 0.6, 0.2), "sky_night": (0.15, 0.1, 0.25), # [CONSTANTS] Sky colors
        "grass1": (0.9, 0.8, 0.2), "grass2": (0.8, 0.7, 0.15), # [CONSTANTS] Grass colors
        "road1": (0.6, 0.5, 0.3), "road2": (0.5, 0.4, 0.2), # [CONSTANTS] Road colors
        "skyline": (0.6, 0.4, 0.1), "building": (0.7, 0.45, 0.15), # [CONSTANTS] Building colors
        "rumble_l": (0.95, 0.9, 0.5), "rumble_d": (0.85, 0.4, 0.1), # [CONSTANTS] Rumble colors
        "boost": (0.2, 0.8, 0.95), "token": (0.95, 0.8, 0.1), # [CONSTANTS] Effect colors
    }, # [CONSTANTS] Desert palette end
    "MOUNTAIN": { # [CONSTANTS] Mountain palette start
        "sky_day": (0.6, 0.7, 0.95), "sky_night": (0.1, 0.15, 0.25), # [CONSTANTS] Sky colors
        "grass1": (0.4, 0.7, 0.3), "grass2": (0.3, 0.6, 0.2), # [CONSTANTS] Grass colors
        "road1": (0.4, 0.45, 0.5), "road2": (0.3, 0.35, 0.4), # [CONSTANTS] Road colors
        "skyline": (0.3, 0.4, 0.55), "building": (0.4, 0.5, 0.65), # [CONSTANTS] Building colors
        "rumble_l": (0.85, 0.85, 0.95), "rumble_d": (0.2, 0.3, 0.7), # [CONSTANTS] Rumble colors
        "boost": (0.1, 0.85, 0.9), "token": (0.95, 0.85, 0.1), # [CONSTANTS] Effect colors
    }, # [CONSTANTS] Mountain palette end
    "COASTAL": { # [CONSTANTS] Coastal palette start
        "sky_day": (0.4, 0.75, 0.95), "sky_night": (0.05, 0.1, 0.25), # [CONSTANTS] Sky colors
        "grass1": (0.3, 0.85, 0.4), "grass2": (0.2, 0.75, 0.3), # [CONSTANTS] Grass colors
        "road1": (0.45, 0.45, 0.45), "road2": (0.35, 0.35, 0.35), # [CONSTANTS] Road colors
        "skyline": (0.1, 0.2, 0.45), "building": (0.2, 0.35, 0.5), # [CONSTANTS] Building colors
        "rumble_l": (0.85, 0.85, 0.95), "rumble_d": (0.1, 0.3, 0.8), # [CONSTANTS] Rumble colors
        "boost": (0.15, 0.8, 0.9), "token": (0.95, 0.85, 0.1), # [CONSTANTS] Effect colors
    }, # [CONSTANTS] Coastal palette end
    "FOREST": { # [CONSTANTS] Forest palette start
        "sky_day": (0.5, 0.7, 0.85), "sky_night": (0.05, 0.1, 0.2), # [CONSTANTS] Sky colors
        "grass1": (0.1, 0.75, 0.15), "grass2": (0.05, 0.65, 0.1), # [CONSTANTS] Grass colors
        "road1": (0.4, 0.4, 0.4), "road2": (0.3, 0.3, 0.3), # [CONSTANTS] Road colors
        "skyline": (0.1, 0.3, 0.15), "building": (0.15, 0.35, 0.2), # [CONSTANTS] Building colors
        "rumble_l": (0.85, 0.85, 0.85), "rumble_d": (0.8, 0.2, 0.1), # [CONSTANTS] Rumble colors
        "boost": (0.2, 0.85, 0.75), "token": (0.95, 0.85, 0.1), # [CONSTANTS] Effect colors
    }, # [CONSTANTS] Forest palette end
    "CANYON": { # [CONSTANTS] Canyon palette start
        "sky_day": (0.95, 0.55, 0.3), "sky_night": (0.2, 0.1, 0.15), # [CONSTANTS] Sky colors
        "grass1": (0.75, 0.45, 0.2), "grass2": (0.65, 0.35, 0.15), # [CONSTANTS] Grass colors
        "road1": (0.55, 0.45, 0.4), "road2": (0.45, 0.35, 0.3), # [CONSTANTS] Road colors
        "skyline": (0.65, 0.25, 0.15), "building": (0.75, 0.35, 0.2), # [CONSTANTS] Building colors
        "rumble_l": (0.95, 0.85, 0.65), "rumble_d": (0.85, 0.25, 0.15), # [CONSTANTS] Rumble colors
        "boost": (0.35, 0.75, 0.8), "token": (0.95, 0.85, 0.1), # [CONSTANTS] Effect colors
    }, # [CONSTANTS] Canyon palette end
} # [CONSTANTS] Palette dictionary end

# ============================================================================= # [SECTION] Separator
# GLOBAL STATE # [SECTION] Global State section start
# ============================================================================= # [SECTION] Separator

camera = {"x": 0.0, "y": CAMERA_HEIGHT, "z": 0.0, "depth": CAMERA_DEPTH} # [STATE] Camera position dict
player = {"speed": 0.0, "max_speed": MAX_SPEED, "x": 0.0, "z": 0.0, "lap": 0} # [STATE] Player state dict
controls = {"up": False, "down": False, "left": False, "right": False} # [STATE] Input state dict
control_until = {"up": 0.0, "down": 0.0, "left": 0.0, "right": 0.0} # [STATE] Input timeout dict
score = { # [STATE] Score dict start
    "tokens": 0, # [STATE] Token count
    "hits": 0, # [STATE] Collision count
    "overtakes": 0, # [STATE] Overtake count
    "drifts": 0, # [STATE] Drift count
    "boost_used": 0, # [STATE] Boost usage count
    "respawns": 0, # [STATE] Respawn count
    "damage": 0.0, # [STATE] Damage value
} # [STATE] Score dict end
race = { # [STATE] Race dict start
    "laps": 0, # [STATE] Current lap
    "max_laps": NUM_LAPS, # [STATE] Total laps
    "lap_start": 0.0, # [STATE] Lap start time
    "lap_times": [], # [STATE] Lap time history
    "done": False, # [STATE] Race finished flag
    "start_time": 0.0, # [STATE] Race start time
    "lap_armed": False, # [STATE] Lap detection flag
} # [STATE] Race dict end
camera_mode = "tpp"  # "tpp" (third-person chase) or "fpp" (first-person steer) # [STATE] Camera mode
boost_zones = [] # [STATE] Boost zones list
particles = [] # [STATE] Particle list
world_time = 0.0 # [STATE] Global time counter
atmosphere = {"time": 0.0, "brightness": 1.0, "is_night": False, "phase": "day"} # [STATE] Atmosphere dict
player_heading = 0.0 # [STATE] Player car heading
throttle_ramp = 0.0 # [STATE] Throttle interpolation
last_player_x = 0.0 # [STATE] Previous X position
last_time = 0.0 # [STATE] Last frame time
quit_requested = False # [STATE] Quit flag
segments = [] # [STATE] Track segments list
tokens = [] # [STATE] Token objects list
props = [] # [STATE] Prop objects list
opponents = [] # [STATE] AI opponents list
minimap_points = [] # [STATE] Minimap coordinates

# Game state machine # [STATE] State machine comment
game_state = "menu" # [STATE] Current game state
menu_option = 0 # [STATE] Menu selection index
pause_option = 0 # [STATE] Pause selection index
finish_option = 0 # [STATE] Finish selection index
countdown_timer = 0.0 # [STATE] Countdown timer
banner_text = "" # [STATE] Banner message text
banner_timer = 0.0 # [STATE] Banner display timer
speedometer_angle = 0.0 # [STATE] Speedometer needle angle

# Level/profile state # [STATE] Profile state comment
level_index = 0 # [STATE] Current level index
level_name = "CITY" # [STATE] Current level name
difficulty_index = 1 # [STATE] Current difficulty
ai_count = NUM_AI # [STATE] AI count variable
total_tokens_bank = 0 # [STATE] Persistent token bank
best_times = {} # [STATE] Best race times
best_lap_times = {} # [STATE] Best lap times
ghost_laps = {} # [STATE] Ghost replay data
unlocked_levels = 1 # [STATE] Unlocked level count
sound_on = True # [STATE] Sound toggle
music_on = True # [STATE] Music toggle
keybinds = {"throttle": "w", "brake": "s", "left": "a", "right": "d"} # [STATE] Key bindings
waiting_for_bind = None # [STATE] Rebind state

# Ghost replay system # [STATE] Ghost system comment
current_lap_trace = [] # [STATE] Current lap path
last_lap_frame_mark = 0 # [STATE] Last lap frame index
race_frame = 0 # [STATE] Total race frames

# Drift tracking # [STATE] Drift tracking comment
drift_combo = 0 # [STATE] Current drift combo
max_drift_combo = 0 # [STATE] Max drift combo
drift_score = 0 # [STATE] Drift score total
boost_active_timer = 0.0 # [STATE] Boost timer
boost_flash_timer = 0.0 # [STATE] Boost flash timer
respawn_prompt_timer = 0.0 # [STATE] Respawn prompt timer
respawn_invuln_timer = 0.0 # [STATE] Respawn invulnerability timer
last_collision_source = "" # [STATE] Last collision source

# ============================================================================= # [SECTION] Separator
# UTILITY FUNCTIONS # [SECTION] Utility section start
# ============================================================================= # [SECTION] Separator

def clamp(v, lo, hi): # [UTILITY] Define clamp function
    """Clamp value between lo and hi.""" # [UTILITY] Docstring
    return lo if v < lo else hi if v > hi else v # [UTILITY] Return clamped value

def wrap_z(z): # [UTILITY] Define wrap_z function
    """Wrap z coordinate to track length.""" # [UTILITY] Docstring
    while z >= TRACK_LENGTH: # [UTILITY] Loop while over length
        z -= TRACK_LENGTH # [UTILITY] Subtract track length
    while z < 0: # [UTILITY] Loop while under zero
        z += TRACK_LENGTH # [UTILITY] Add track length
    return z # [UTILITY] Return wrapped z

def lerp_color(c1, c2, t): # [UTILITY] Define lerp_color function
    """Linear interpolate between two RGB colors.""" # [UTILITY] Docstring
    t = clamp(t, 0.0, 1.0) # [UTILITY] Clamp interpolation factor
    return ( # [UTILITY] Return tuple start
        c1[0] + (c2[0] - c1[0]) * t, # [UTILITY] Interpolate Red
        c1[1] + (c2[1] - c1[1]) * t, # [UTILITY] Interpolate Green
        c1[2] + (c2[2] - c1[2]) * t, # [UTILITY] Interpolate Blue
    ) # [UTILITY] Return tuple end

def current_palette(): # [UTILITY] Define current_palette function
    """Get the current location palette.""" # [UTILITY] Docstring
    return LOCATION_PALETTES.get(level_name, LOCATION_PALETTES["CITY"]) # [UTILITY] Return palette

def day_night_mix(): # [UTILITY] Define day_night_mix function
    """Calculate day/night cycle blend factor (0=night, 1=day).""" # [UTILITY] Docstring
    return atmosphere["brightness"] # [UTILITY] Return brightness

def update_atmosphere(dt): # [UTILITY] Define update_atmosphere function
    """ # [DAY/NIGHT CYCLE] Master clock for game world.
    Time Progression: Scales infinitely between 0.0 and 1.0. # [DAY/NIGHT CYCLE] Time logic
    Cosine Mapping: Maps linear time to 360-degree wave. # [DAY/NIGHT CYCLE] Mapping logic
    Visibility Floor: Guarantees ambient light never drops below 0.2. # [DAY/NIGHT CYCLE] Floor logic
    """ # [DAY/NIGHT CYCLE] Docstring end
    atmosphere["time"] = (atmosphere["time"] + dt * 0.015) % 1.0 # [DAY/NIGHT CYCLE] Update time
    brightness = (math.cos(atmosphere["time"] * 2.0 * math.pi) + 1.0) * 0.5 # [DAY/NIGHT CYCLE] Calc brightness
    atmosphere["brightness"] = max(0.2, brightness) # [DAY/NIGHT CYCLE] Clamp brightness
    atmosphere["is_night"] = atmosphere["brightness"] < 0.45 # [DAY/NIGHT CYCLE] Set night flag

    # Determine phase name # [DAY/NIGHT CYCLE] Phase comment
    if atmosphere["brightness"] > 0.7: # [DAY/NIGHT CYCLE] Check day
        atmosphere["phase"] = "day" # [DAY/NIGHT CYCLE] Set day
    elif atmosphere["brightness"] > 0.45: # [DAY/NIGHT CYCLE] Check dusk
        atmosphere["phase"] = "dusk" # [DAY/NIGHT CYCLE] Set dusk
    elif atmosphere["brightness"] > 0.3: # [DAY/NIGHT CYCLE] Check night
        atmosphere["phase"] = "night" # [DAY/NIGHT CYCLE] Set night
    else: # [DAY/NIGHT CYCLE] Else dawn
        atmosphere["phase"] = "dawn" # [DAY/NIGHT CYCLE] Set dawn

# ============================================================================= # [SECTION] Separator
# DRAWING PRIMITIVES (STRICT IMMEDIATE MODE) # [SECTION] Drawing section start
# ============================================================================= # [SECTION] Separator

def quad(x1, y1, x2, y2, color): # [RENDER] Define quad function
    """Draw an axis-aligned quad.""" # [RENDER] Docstring
    glColor3f(color[0], color[1], color[2]) # [RENDER] Set color
    glBegin(GL_QUADS) # [RENDER] Begin quads
    glVertex2f(x1, y1) # [RENDER] Vertex 1
    glVertex2f(x2, y1) # [RENDER] Vertex 2
    glVertex2f(x2, y2) # [RENDER] Vertex 3
    glVertex2f(x1, y2) # [RENDER] Vertex 4
    glEnd() # [RENDER] End quads

def gradient_quad(x1, y1, x2, y2, bottom_color, top_color): # [RENDER] Define gradient_quad
    """Draw a vertical gradient quad using per-vertex colors.""" # [RENDER] Docstring
    glBegin(GL_QUADS) # [RENDER] Begin quads
    glColor3f(bottom_color[0], bottom_color[1], bottom_color[2]) # [RENDER] Set bottom color
    glVertex2f(x1, y1) # [RENDER] Vertex 1
    glVertex2f(x2, y1) # [RENDER] Vertex 2
    glColor3f(top_color[0], top_color[1], top_color[2]) # [RENDER] Set top color
    glVertex2f(x2, y2) # [RENDER] Vertex 3
    glVertex2f(x1, y2) # [RENDER] Vertex 4
    glEnd() # [RENDER] End quads

def trapezoid(x1, y1, w1, x2, y2, w2, color): # [RENDER] Define trapezoid function
    """Draw a trapezoid (for perspective road segments).""" # [RENDER] Docstring
    glColor3f(color[0], color[1], color[2]) # [RENDER] Set color
    glBegin(GL_QUADS) # [RENDER] Begin quads
    glVertex2f(x1 - w1, y1) # [RENDER] Vertex 1
    glVertex2f(x1 + w1, y1) # [RENDER] Vertex 2
    glVertex2f(x2 + w2, y2) # [RENDER] Vertex 3
    glVertex2f(x2 - w2, y2) # [RENDER] Vertex 4
    glEnd() # [RENDER] End quads

def line(x1, y1, x2, y2, color): # [RENDER] Define line function
    """Draw a line segment.""" # [RENDER] Docstring
    glColor3f(color[0], color[1], color[2]) # [RENDER] Set color
    glBegin(GL_LINES) # [RENDER] Begin lines
    glVertex2f(x1, y1) # [RENDER] Vertex 1
    glVertex2f(x2, y2) # [RENDER] Vertex 2
    glEnd() # [RENDER] End lines

def draw_circle_outline(cx, cy, radius, color, segments=16, radius_y=None): # [RENDER] Define circle
    """Draw a circle outline using 2D vertices (GL_LINES).""" # [RENDER] Docstring
    if radius_y is None: # [RENDER] Check radius_y
        radius_y = radius # [RENDER] Set radius_y
    glColor3f(color[0], color[1], color[2]) # [RENDER] Set color
    glBegin(GL_LINES) # [RENDER] Begin lines
    for i in range(segments): # [RENDER] Loop segments
        a1 = (i / segments) * 2.0 * math.pi # [RENDER] Calc angle 1
        a2 = ((i + 1) / segments) * 2.0 * math.pi # [RENDER] Calc angle 2
        x1 = cx + math.cos(a1) * radius # [RENDER] Calc x1
        y1 = cy + math.sin(a1) * radius_y # [RENDER] Calc y1
        x2 = cx + math.cos(a2) * radius # [RENDER] Calc x2
        y2 = cy + math.sin(a2) * radius_y # [RENDER] Calc y2
        glVertex2f(x1, y1) # [RENDER] Vertex 1
        glVertex2f(x2, y2) # [RENDER] Vertex 2
    glEnd() # [RENDER] End lines

# ============================================================================= # [SECTION] Separator
# BLOCK TEXT RENDERING # [SECTION] Text Rendering section start
# ============================================================================= # [SECTION] Separator

FONT_GLYPHS = { # [RENDER] Font dictionary start
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"], # [RENDER] Glyph A
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"], # [RENDER] Glyph B
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"], # [RENDER] Glyph C
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"], # [RENDER] Glyph D
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"], # [RENDER] Glyph E
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"], # [RENDER] Glyph F
    "G": ["01111", "10000", "10000", "10111", "10001", "10001", "01111"], # [RENDER] Glyph G
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"], # [RENDER] Glyph H
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"], # [RENDER] Glyph I
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"], # [RENDER] Glyph J
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"], # [RENDER] Glyph K
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"], # [RENDER] Glyph L
    "M": ["10001", "11011", "10101", "10001", "10001", "10001", "10001"], # [RENDER] Glyph M
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"], # [RENDER] Glyph N
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"], # [RENDER] Glyph O
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"], # [RENDER] Glyph P
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"], # [RENDER] Glyph Q
    "R": ["11110", "10001", "10001", "11110", "10010", "10001", "10001"], # [RENDER] Glyph R
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"], # [RENDER] Glyph S
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"], # [RENDER] Glyph T
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"], # [RENDER] Glyph U
    "V": ["10001", "10001", "10001", "10001", "01010", "01010", "00100"], # [RENDER] Glyph V
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"], # [RENDER] Glyph W
    "X": ["10001", "01010", "00100", "00100", "00100", "01010", "10001"], # [RENDER] Glyph X
    "Y": ["10001", "01010", "00100", "00100", "00100", "00100", "00100"], # [RENDER] Glyph Y
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"], # [RENDER] Glyph Z
    "0": ["01110", "10011", "10101", "10101", "10101", "11001", "01110"], # [RENDER] Glyph 0
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"], # [RENDER] Glyph 1
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"], # [RENDER] Glyph 2
    "3": ["11110", "00001", "00001", "00110", "00001", "00001", "11110"], # [RENDER] Glyph 3
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"], # [RENDER] Glyph 4
    "5": ["11111", "10000", "11110", "00001", "00001", "00001", "11110"], # [RENDER] Glyph 5
    "6": ["01111", "10000", "10000", "11110", "10001", "10001", "01110"], # [RENDER] Glyph 6
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"], # [RENDER] Glyph 7
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"], # [RENDER] Glyph 8
    "9": ["01110", "10001", "10001", "01111", "00001", "00001", "11110"], # [RENDER] Glyph 9
    ":": ["00000", "00100", "00000", "00000", "00000", "00100", "00000"], # [RENDER] Glyph :
    ".": ["00000", "00000", "00000", "00000", "00000", "00000", "00100"], # [RENDER] Glyph .
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"], # [RENDER] Glyph /
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"], # [RENDER] Glyph -
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"], # [RENDER] Glyph +
    ">": ["10000", "01000", "00100", "00010", "00100", "01000", "10000"], # [RENDER] Glyph >
    "<": ["00001", "00010", "00100", "01000", "00100", "00010", "00001"], # [RENDER] Glyph <
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"], # [RENDER] Glyph Space
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"], # [RENDER] Glyph !
    "'": ["00100", "00100", "00000", "00000", "00000", "00000", "00000"], # [RENDER] Glyph '
    "_": ["00000", "00000", "00000", "00000", "00000", "00000", "11111"], # [RENDER] Glyph _
    "=": ["00000", "00000", "11111", "00000", "11111", "00000", "00000"], # [RENDER] Glyph =
} # [RENDER] Font dictionary end

def draw_block_char(x, y, unit, ch, color): # [RENDER] Define draw_block_char
    """Draw a single block character.""" # [RENDER] Docstring
    rows = FONT_GLYPHS.get(ch.upper(), FONT_GLYPHS[" "]) # [RENDER] Get glyph rows
    glColor3f(color[0], color[1], color[2]) # [RENDER] Set color
    glBegin(GL_QUADS) # [RENDER] Begin quads
    for ry, row in enumerate(rows): # [RENDER] Loop rows
        for rx, bit in enumerate(row): # [RENDER] Loop bits
            if bit == "1": # [RENDER] Check bit
                px = x + rx * unit # [RENDER] Calc pixel x
                py = y + (6 - ry) * unit # [RENDER] Calc pixel y
                glVertex2f(px, py) # [RENDER] Vertex 1
                glVertex2f(px + unit, py) # [RENDER] Vertex 2
                glVertex2f(px + unit, py + unit) # [RENDER] Vertex 3
                glVertex2f(px, py + unit) # [RENDER] Vertex 4
    glEnd() # [RENDER] End quads

def draw_text(x, y, unit, text, color): # [RENDER] Define draw_text
    """Draw a text string.""" # [RENDER] Docstring
    cursor = x # [RENDER] Init cursor
    for ch in text: # [RENDER] Loop chars
        draw_block_char(cursor, y, unit, ch, color) # [RENDER] Draw char
        cursor += unit * 6 # [RENDER] Move cursor

def draw_number(x, y, size, value, digits, color): # [RENDER] Define draw_number
    """Draw a zero-padded number.""" # [RENDER] Docstring
    v = max(0, int(value)) # [RENDER] Clamp value
    text = str(v).rjust(digits, "0")[-digits:] # [RENDER] Format text
    draw_text(x, y, size, text, color) # [RENDER] Draw text

def draw_time_mmss_cc(x, y, size, seconds, color): # [RENDER] Define draw_time
    """Draw time in MM:SS.cc format.""" # [RENDER] Docstring
    total_cs = max(0, int(seconds * 100)) # [RENDER] Calc centiseconds
    minutes = total_cs // 6000 # [RENDER] Calc minutes
    rem = total_cs % 6000 # [RENDER] Calc remainder
    secs = rem // 100 # [RENDER] Calc seconds
    cs = rem % 100 # [RENDER] Calc centiseconds
    text = f"{minutes}:{secs:02d}.{cs:02d}" # [RENDER] Format string
    draw_text(x, y, size, text, color) # [RENDER] Draw text

def frames_to_time_str(frames): # [RENDER] Define frames_to_time_str
    """Convert frame count to time string.""" # [RENDER] Docstring
    secs = frames // 60 # [RENDER] Calc seconds
    mins = secs // 60 # [RENDER] Calc minutes
    rem = secs % 60 # [RENDER] Calc remainder
    hund = int((frames % 60) * (100.0 / 60.0)) # [RENDER] Calc hundredths
    return f"{mins:02d}:{rem:02d}.{hund:02d}" # [RENDER] Return string


def tokens_display_text(): # [RENDER] Define tokens_display_text
    """Display score tokens with sign preserved after spending.""" # [RENDER] Docstring
    value = int(score["tokens"]) # [RENDER] Get value
    if value < 0: # [RENDER] Check negative
        return str(value) # [RENDER] Return string
    return str(value).rjust(3, "0") # [RENDER] Return padded string


def entity_progress_player(): # [LOGIC] Define entity_progress_player
    return race["laps"] * TRACK_LENGTH + player["z"] # [LOGIC] Calc player progress


def entity_progress_ai(ai): # [LOGIC] Define entity_progress_ai
    return ai["lap"] * TRACK_LENGTH + ai["z"] # [LOGIC] Calc AI progress


def race_rank_for_progress(progress_value): # [LOGIC] Define race_rank_for_progress
    rank = 1 # [LOGIC] Init rank
    if entity_progress_player() > progress_value: # [LOGIC] Check player
        rank += 1 # [LOGIC] Increment rank
    for ai in opponents: # [LOGIC] Loop opponents
        if entity_progress_ai(ai) > progress_value: # [LOGIC] Check AI
            rank += 1 # [LOGIC] Increment rank
    return rank # [LOGIC] Return rank


def ai_position(ai): # [LOGIC] Define ai_position
    return race_rank_for_progress(entity_progress_ai(ai)) # [LOGIC] Return AI rank


def activate_player_boost(): # [BOOST SYSTEM] Define activate_player_boost
    """Spend tokens and activate player boost.""" # [BOOST SYSTEM] Docstring
    global boost_active_timer, boost_flash_timer # [BOOST SYSTEM] Declare globals

    if game_state != "race" or race["done"] or score["tokens"] < BOOST_COST: # [BOOST SYSTEM] Check conditions
        return False # [BOOST SYSTEM] Return false

    score["tokens"] -= BOOST_COST # [BOOST SYSTEM] Deduct tokens
    score["boost_used"] += 1 # [BOOST SYSTEM] Increment boost count
    boost_active_timer = BOOST_DURATION # [BOOST SYSTEM] Set timer
    boost_flash_timer = BOOST_DURATION # [BOOST SYSTEM] Set flash timer
    show_banner("BOOST ACTIVATED!") # [BOOST SYSTEM] Show banner
    return True # [BOOST SYSTEM] Return true


def attempt_respawn(): # [RESPAWN SYSTEM] Define attempt_respawn
    """Spend tokens and respawn the player safely within the current race.""" # [RESPAWN SYSTEM] Docstring
    global respawn_prompt_timer, respawn_invuln_timer, last_collision_source # [RESPAWN SYSTEM] Globals

    if game_state != "race" or race["done"] or respawn_prompt_timer <= 0.0 or score["tokens"] < RESPAWN_COST: # [RESPAWN SYSTEM] Check
        return False # [RESPAWN SYSTEM] Return false

    score["tokens"] -= RESPAWN_COST # [RESPAWN SYSTEM] Deduct tokens
    score["respawns"] += 1 # [RESPAWN SYSTEM] Increment respawns
    respawn_prompt_timer = 0.0 # [RESPAWN SYSTEM] Reset prompt
    respawn_invuln_timer = RESPAWN_INVULN_DURATION # [RESPAWN SYSTEM] Set invuln
    last_collision_source = "" # [RESPAWN SYSTEM] Reset source
    player["x"] = 0.0 # [RESPAWN SYSTEM] Reset X
    player["speed"] = max(player["speed"] * 0.6, 110.0) # [RESPAWN SYSTEM] Set speed
    show_banner("RESPAWNED!") # [RESPAWN SYSTEM] Show banner
    return True # [RESPAWN SYSTEM] Return true

def apply_collision_damage(source, impact_speed): # [COLLISION DAMAGE] Define apply_collision_damage
    """Apply speed-based collision damage and trigger crash when needed.""" # [COLLISION DAMAGE] Docstring
    global game_state, respawn_prompt_timer, last_collision_source # [COLLISION DAMAGE] Globals

    if impact_speed >= CRASH_SPEED_THRESHOLD: # [COLLISION DAMAGE] Check crash speed
        score["hits"] += 1 # [COLLISION DAMAGE] Increment hits
        score["damage"] = MAX_DAMAGE # [COLLISION DAMAGE] Set max damage
        player["speed"] = 0.0 # [COLLISION DAMAGE] Stop player
        game_state = "crash" # [COLLISION DAMAGE] Set state
        respawn_prompt_timer = 0.0 # [COLLISION DAMAGE] Reset prompt
        last_collision_source = source # [COLLISION DAMAGE] Set source
        show_banner("HEAVY CRASH! PRESS R OR ENTER TO RESTART") # [COLLISION DAMAGE] Banner
        return # [COLLISION DAMAGE] Return

    if source == "prop": # [COLLISION DAMAGE] Check prop
        score["damage"] += DAMAGE_FROM_PROP # [COLLISION DAMAGE] Add prop damage
        player["speed"] *= 0.35 # [COLLISION DAMAGE] Reduce speed
    else: # [COLLISION DAMAGE] Else AI
        score["damage"] += DAMAGE_FROM_AI # [COLLISION DAMAGE] Add AI damage
        player["speed"] *= 0.55 # [COLLISION DAMAGE] Reduce speed

    score["hits"] += 1 # [COLLISION DAMAGE] Increment hits
    if score["damage"] >= MAX_DAMAGE: # [COLLISION DAMAGE] Check max damage
        score["damage"] = MAX_DAMAGE # [COLLISION DAMAGE] Clamp damage
        player["speed"] = 0.0 # [COLLISION DAMAGE] Stop player
        game_state = "crash" # [COLLISION DAMAGE] Set state
        respawn_prompt_timer = 0.0 # [COLLISION DAMAGE] Reset prompt
        last_collision_source = source # [COLLISION DAMAGE] Set source
        show_banner("CAR DESTROYED! PRESS R OR ENTER TO RESTART") # [COLLISION DAMAGE] Banner
        return # [COLLISION DAMAGE] Return

    show_banner(f"DAMAGE {int(score['damage'])}%") # [COLLISION DAMAGE] Show damage

# ============================================================================= # [SECTION] Separator
# CAR DRAWING # [SECTION] Car Drawing section start
# ============================================================================= # [SECTION] Separator

def draw_car(x, y, scale, color, yaw=0.0): # [RENDER] Define draw_car
    """Draw player car (third-person view).""" # [RENDER] Docstring
    w = 24.0 * scale # [RENDER] Calc width
    h = 14.0 * scale # [RENDER] Calc height
    yaw_shift = clamp(yaw, -1.0, 1.0) * w * 0.28 # [RENDER] Calc yaw shift

    def skew_quad(cx, y0, y1, half_w0, half_w1, col): # [RENDER] Define skew_quad
        glColor3f(col[0], col[1], col[2]) # [RENDER] Set color
        glBegin(GL_QUADS) # [RENDER] Begin quads
        glVertex2f(cx - half_w0, y0) # [RENDER] Vertex 1
        glVertex2f(cx + half_w0, y0) # [RENDER] Vertex 2
        glVertex2f(cx + yaw_shift + half_w1, y1) # [RENDER] Vertex 3
        glVertex2f(cx + yaw_shift - half_w1, y1) # [RENDER] Vertex 4
        glEnd() # [RENDER] End quads

    # Main body # [RENDER] Comment
    skew_quad(x, y, y + h, w, w, color) # [RENDER] Draw body

    # Windshield # [RENDER] Comment
    skew_quad(x, y + h * 0.5, y + h * 1.25, w * 0.55, w * 0.55, (0.55, 0.75, 0.95)) # [RENDER] Draw windshield

    # Rear window # [RENDER] Comment
    skew_quad(x, y + h * 0.15, y + h * 0.48, w * 0.35, w * 0.35, (0.45, 0.65, 0.85)) # [RENDER] Draw rear window

    # Wheels # [RENDER] Comment
    skew_quad(x - w * 0.70, y - h * 0.15, y + h * 0.35, w * 0.15, w * 0.15, (0.08, 0.08, 0.08)) # [RENDER] Draw wheel L
    skew_quad(x + w * 0.70, y - h * 0.15, y + h * 0.35, w * 0.15, w * 0.15, (0.08, 0.08, 0.08)) # [RENDER] Draw wheel R

    # Taillights # [RENDER] Comment
    skew_quad(x - w * 0.575, y + h * 0.15, y + h * 0.35, w * 0.125, w * 0.125, (0.9, 0.15, 0.15)) # [RENDER] Draw light L
    skew_quad(x + w * 0.575, y + h * 0.15, y + h * 0.35, w * 0.125, w * 0.125, (0.9, 0.15, 0.15)) # [RENDER] Draw light R

    # Spoiler # [RENDER] Comment
    skew_quad(x, y + h * 0.6, y + h * 0.72, w * 0.9, w * 0.9, color) # [RENDER] Draw spoiler
    skew_quad(x - w * 0.8, y + h * 0.55, y + h * 0.65, w * 0.05, w * 0.05, (0.2, 0.2, 0.2)) # [RENDER] Draw support L
    skew_quad(x + w * 0.8, y + h * 0.55, y + h * 0.65, w * 0.05, w * 0.05, (0.2, 0.2, 0.2)) # [RENDER] Draw support R

def draw_small_car(x, y, scale, color): # [RENDER] Define draw_small_car
    """Draw opponent/ghost car (small, for distance).""" # [RENDER] Docstring
    w = max(2.5, 16.0 * scale) # [RENDER] Calc width
    h = max(2.0, 10.0 * scale) # [RENDER] Calc height

    # Body # [RENDER] Comment
    quad(x - w, y, x + w, y + h, color) # [RENDER] Draw body

    # Windshield # [RENDER] Comment
    quad(x - w * 0.45, y + h * 0.35, x + w * 0.45, y + h * 1.0, (0.5, 0.7, 0.9)) # [RENDER] Draw windshield

    # Wheels # [RENDER] Comment
    quad(x - w * 0.8, y - h * 0.1, x - w * 0.55, y + h * 0.3, (0.1, 0.1, 0.1)) # [RENDER] Draw wheel L
    quad(x + w * 0.55, y - h * 0.1, x + w * 0.8, y + h * 0.3, (0.1, 0.1, 0.1)) # [RENDER] Draw wheel R

# ============================================================================= # [SECTION] Separator
# TRACK GENERATION # [SECTION] Track Generation section start
# ============================================================================= # [SECTION] Separator

def build_track(): # [TRACK GENERATION] Define build_track
    """Generate procedural track with curves, hills, and objects.""" # [TRACK GENERATION] Docstring
    global segments, tokens, props, opponents, boost_zones, particles # [TRACK GENERATION] Globals
    global TOTAL_SEGMENTS, TRACK_LENGTH # [TRACK GENERATION] Globals

    preset = LEVEL_PRESETS[level_index] # [TRACK GENERATION] Get preset
    seed = preset[1] # [TRACK GENERATION] Get seed
    curve_scale = preset[2] # [TRACK GENERATION] Get curve scale
    hill_scale = preset[3] # [TRACK GENERATION] Get hill scale
    rng = random.Random(seed) # [TRACK GENERATION] Init RNG

    segments = [] # [TRACK GENERATION] Reset segments
    tokens = [] # [TRACK GENERATION] Reset tokens
    props = [] # [TRACK GENERATION] Reset props
    opponents = [] # [TRACK GENERATION] Reset opponents
    boost_zones = [] # [TRACK GENERATION] Reset boost zones
    particles = [] # [TRACK GENERATION] Reset particles

    def append_segment(curve_value): # [TRACK GENERATION] Define append_segment
        i = len(segments) # [TRACK GENERATION] Get index
        segments.append({ # [TRACK GENERATION] Append segment
            "z": i * SEGMENT_LENGTH, # [TRACK GENERATION] Set Z
            "curve": curve_value, # [TRACK GENERATION] Set curve
            "y": 0.0, # [TRACK GENERATION] Set Y
            "color_light": (i % 2 == 0), # [TRACK GENERATION] Set color flag
        }) # [TRACK GENERATION] End append

    def append_straight(count): # [TRACK GENERATION] Define append_straight
        for _ in range(count): # [TRACK GENERATION] Loop count
            append_segment(0.0) # [TRACK GENERATION] Add straight

    def append_curve(enter_count, hold_count, exit_count, curve_value): # [TRACK GENERATION] Define append_curve
        for j in range(enter_count): # [TRACK GENERATION] Loop enter
            t = j / max(1, enter_count) # [TRACK GENERATION] Calc t
            append_segment(curve_value * (t * t)) # [TRACK GENERATION] Add segment
        for _ in range(hold_count): # [TRACK GENERATION] Loop hold
            append_segment(curve_value) # [TRACK GENERATION] Add segment
        for j in range(exit_count): # [TRACK GENERATION] Loop exit
            t = j / max(1, exit_count) # [TRACK GENERATION] Calc t
            append_segment(curve_value * (1.0 - (1.0 - t) * (1.0 - t))) # [TRACK GENERATION] Add segment

    def append_s_turn(curve_value): # [TRACK GENERATION] Define append_s_turn
        enter = int(rng.uniform(10, 16)) # [TRACK GENERATION] Rand enter
        hold = int(rng.uniform(14, 28)) # [TRACK GENERATION] Rand hold
        exit_count = int(rng.uniform(10, 16)) # [TRACK GENERATION] Rand exit
        append_curve(enter, hold, exit_count, curve_value) # [TRACK GENERATION] Add curve
        append_curve(enter, int(hold * 0.95), exit_count, -curve_value * 1.05) # [TRACK GENERATION] Add reverse

    def append_hard_turn(direction): # [TRACK GENERATION] Define append_hard_turn
        """Create a sustained hard left/right corner block.""" # [TRACK GENERATION] Docstring
        hard_curve = (0.0135 + rng.random() * 0.0065) * curve_scale * direction # [TRACK GENERATION] Calc curve
        append_curve( # [TRACK GENERATION] Call append_curve
            int(rng.uniform(6, 10)),    # quick turn-in # [TRACK GENERATION] Enter
            int(rng.uniform(30, 50)),   # long hard hold # [TRACK GENERATION] Hold
            int(rng.uniform(8, 12)),    # short unwind # [TRACK GENERATION] Exit
            hard_curve, # [TRACK GENERATION] Curve
        ) # [TRACK GENERATION] End call

    # Build guaranteed alternating left/right corner sections to avoid straight-only tracks. # [TRACK GENERATION] Comment
    num_sections = 34 # [TRACK GENERATION] Set sections
    direction = 1.0 # [TRACK GENERATION] Init direction
    append_straight(8) # [TRACK GENERATION] Add start straight
    for section in range(num_sections): # [TRACK GENERATION] Loop sections
        if section % 2 == 1: # [TRACK GENERATION] Check odd
            direction *= -1.0 # [TRACK GENERATION] Flip direction

        pattern = section % 4 # [TRACK GENERATION] Get pattern
        if pattern in (0, 1): # [TRACK GENERATION] Check pattern
            # Most sections are hard commits: strong right/left corners. # [TRACK GENERATION] Comment
            append_hard_turn(direction) # [TRACK GENERATION] Add hard turn
        elif pattern == 2: # [TRACK GENERATION] Check pattern
            # Very strong chicane to force correction drift. # [TRACK GENERATION] Comment
            base_curve = (0.010 + rng.random() * 0.006) * curve_scale * direction # [TRACK GENERATION] Calc curve
            append_s_turn(base_curve * 1.9) # [TRACK GENERATION] Add S turn
        else: # [TRACK GENERATION] Else
            # Occasional medium corner to vary rhythm. # [TRACK GENERATION] Comment
            base_curve = (0.008 + rng.random() * 0.005) * curve_scale * direction # [TRACK GENERATION] Calc curve
            append_curve( # [TRACK GENERATION] Call append_curve
                int(rng.uniform(8, 12)), # [TRACK GENERATION] Enter
                int(rng.uniform(20, 32)), # [TRACK GENERATION] Hold
                int(rng.uniform(8, 12)), # [TRACK GENERATION] Exit
                base_curve * 1.35, # [TRACK GENERATION] Curve
            ) # [TRACK GENERATION] End call

        append_straight(int(rng.uniform(1, 3))) # [TRACK GENERATION] Add straight
    append_straight(8) # [TRACK GENERATION] Add end straight

    TOTAL_SEGMENTS = len(segments) # [TRACK GENERATION] Set total segments
    TRACK_LENGTH = TOTAL_SEGMENTS * SEGMENT_LENGTH # [TRACK GENERATION] Calc track length

    # Generate hills using combined sine waves # [TRACK GENERATION] Comment
    for i in range(TOTAL_SEGMENTS): # [TRACK GENERATION] Loop segments
        wave1 = math.sin((i / TOTAL_SEGMENTS) * math.pi * 2) # [TRACK GENERATION] Calc wave 1
        wave2 = math.sin((i / TOTAL_SEGMENTS) * math.pi * 4) * 0.5 # [TRACK GENERATION] Calc wave 2
        wave3 = math.sin(i * 0.03) * 0.3 # [TRACK GENERATION] Calc wave 3
        segments[i]["y"] = (wave1 + wave2 + wave3) * hill_scale * 100.0 # [TRACK GENERATION] Set Y
        segments[i]["z"] = i * SEGMENT_LENGTH # [TRACK GENERATION] Set Z

    # Place tokens in clusters along the track - LARGER TOKENS # [TRACK GENERATION] Comment
    token_clusters = 10 # [TRACK GENERATION] Set clusters
    tokens_per_cluster = NUM_TOKENS // token_clusters # [TRACK GENERATION] Calc per cluster
    for g in range(token_clusters): # [TRACK GENERATION] Loop clusters
        start = int((TOTAL_SEGMENTS / token_clusters) * g) + rng.randint(8, 25) # [TRACK GENERATION] Calc start
        x_off = rng.uniform(-0.65, 0.65) # [TRACK GENERATION] Rand X offset
        for j in range(tokens_per_cluster): # [TRACK GENERATION] Loop tokens
            seg_idx = (start + j * 3) % TOTAL_SEGMENTS # [TRACK GENERATION] Calc index
            tokens.append({ # [TRACK GENERATION] Append token
                "z": seg_idx * SEGMENT_LENGTH + SEGMENT_LENGTH * 0.5, # [TRACK GENERATION] Set Z
                "x": x_off + rng.uniform(-0.1, 0.1), # [TRACK GENERATION] Set X
                "taken": False, # [TRACK GENERATION] Set taken
                "anim_offset": rng.random() * math.pi * 2, # [TRACK GENERATION] Set anim
            }) # [TRACK GENERATION] End append

    # Place props (MORE TREES AND BUSHES on track sides) # [TRACK GENERATION] Comment
    prop_types = ["tree", "bush", "tree", "bush", "sign", "rock", "building"] # [TRACK GENERATION] Types
    for i in range(NUM_PROPS): # [TRACK GENERATION] Loop props
        seg_idx = rng.randint(0, TOTAL_SEGMENTS - 1) # [TRACK GENERATION] Rand segment
        side = rng.choice([-1, 1]) # [TRACK GENERATION] Rand side
        # 70% vegetation (trees and bushes), 30% other props # [TRACK GENERATION] Comment
        is_vegetation = rng.random() < 0.70 # [TRACK GENERATION] Check veg
        if is_vegetation: # [TRACK GENERATION] If veg
            kind = 0 if rng.random() < 0.55 else 1  # tree or bush # [TRACK GENERATION] Set kind
        else: # [TRACK GENERATION] Else
            kind = rng.randint(2, 6) # [TRACK GENERATION] Set kind
        props.append({ # [TRACK GENERATION] Append prop
            "z": seg_idx * SEGMENT_LENGTH + SEGMENT_LENGTH * 0.5, # [TRACK GENERATION] Set Z
            "x": side * (1.5 + rng.uniform(0.0, 0.8)),  # Wider placement for wider track # [TRACK GENERATION] Set X
            "kind": kind, # [TRACK GENERATION] Set kind
            "kind_name": prop_types[kind], # [TRACK GENERATION] Set name
            "collidable": kind >= 2 and side > 0 and rng.random() < 0.28, # [TRACK GENERATION] Set collidable
        }) # [TRACK GENERATION] End append

    # Create AI opponents # [TRACK GENERATION] Comment
    diff_mul = DIFFICULTY_PRESETS[difficulty_index][1] # [TRACK GENERATION] Get diff mul
    for i in range(ai_count): # [TRACK GENERATION] Loop AI
        opponents.append({ # [TRACK GENERATION] Append AI
            "z": (i + 1) * (TRACK_LENGTH / (ai_count + 2)), # [TRACK GENERATION] Set Z
            "x": rng.uniform(-0.6, 0.6), # [TRACK GENERATION] Set X
            "speed": (35.0 + rng.uniform(-5, 9)) * diff_mul, # [TRACK GENERATION] Set speed
            "color": ( # [TRACK GENERATION] Set color
                rng.random() * 0.6 + 0.3, # [TRACK GENERATION] Red
                rng.random() * 0.5 + 0.2, # [TRACK GENERATION] Green
                rng.random() * 0.5 + 0.2, # [TRACK GENERATION] Blue
            ), # [TRACK GENERATION] End color
            "target_x": rng.uniform(-0.5, 0.5), # [TRACK GENERATION] Set target X
            "lap": 0, # [TRACK GENERATION] Set lap
            "aggression": rng.uniform(0.3, 0.8), # [TRACK GENERATION] Set aggression
            "block_timer": 0.0, # [TRACK GENERATION] Set block timer
            "block_cooldown": rng.uniform(0.5, 2.0), # [TRACK GENERATION] Set cooldown
            "lane_bias": rng.uniform(-0.7, 0.7), # [TRACK GENERATION] Set bias
        }) # [TRACK GENERATION] End append

    # Create boost zones (rare, spaced evenly, and never at z=0 start line) # [TRACK GENERATION] Comment
    spacing = TOTAL_SEGMENTS // max(1, NUM_BOOST_ZONES) # [TRACK GENERATION] Calc spacing
    for i in range(NUM_BOOST_ZONES): # [TRACK GENERATION] Loop zones
        start = (100 + i * spacing) * SEGMENT_LENGTH # [TRACK GENERATION] Calc start
        end = start + SEGMENT_LENGTH * rng.uniform(2.0, 4.0) # [TRACK GENERATION] Calc end
        boost_zones.append((start, end)) # [TRACK GENERATION] Append zone

def build_minimap_points(): # [TRACK GENERATION] Define build_minimap_points
    """Generate 2D minimap track outline.""" # [TRACK GENERATION] Docstring
    pts = [] # [TRACK GENERATION] Init points
    heading = 0.0 # [TRACK GENERATION] Init heading
    mx, mz = 0.0, 0.0 # [TRACK GENERATION] Init coords
    for seg in segments: # [TRACK GENERATION] Loop segments
        heading += seg["curve"] * 0.03 # [TRACK GENERATION] Update heading
        mx += math.sin(heading) * 2 # [TRACK GENERATION] Update X
        mz += math.cos(heading) * 2 # [TRACK GENERATION] Update Z
        pts.append((mx, mz)) # [TRACK GENERATION] Append point
    return pts # [TRACK GENERATION] Return points

# ============================================================================= # [SECTION] Separator
# PROJECTION # [SECTION] Projection section start
# ============================================================================= # [SECTION] Separator

def project(world_x, world_y, world_z, curve_shift): # [PSEUDO-3D RENDERER] Define project
    """Project 3D world point to 2D screen space.""" # [PSEUDO-3D RENDERER] Docstring
    relative_z = world_z - camera["z"] # [PSEUDO-3D RENDERER] Calc relative Z
    if relative_z < 1.0: # [PSEUDO-3D RENDERER] Check near clip
        return None # [PSEUDO-3D RENDERER] Return None
    scale = camera["depth"] / relative_z # [PSEUDO-3D RENDERER] Calc scale
    sx = (WIDTH * 0.5) + scale * (world_x - camera["x"] - curve_shift) * ROAD_PROJECTION_SCALE # [PSEUDO-3D RENDERER] Calc X
    sy = scale * (world_y - camera["y"]) * (HEIGHT * 0.5) + (HEIGHT * 0.5) # [PSEUDO-3D RENDERER] Calc Y
    sw = scale * ROAD_WIDTH * ROAD_PROJECTION_SCALE # [PSEUDO-3D RENDERER] Calc width
    return {"x": sx, "y": sy, "w": sw, "scale": scale} # [PSEUDO-3D RENDERER] Return dict


def segment_index_for_z(world_z): # [PSEUDO-3D RENDERER] Define segment_index_for_z
    """Map an absolute or wrapped world-z value to a track segment index.""" # [PSEUDO-3D RENDERER] Docstring
    return int((world_z % TRACK_LENGTH) / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [PSEUDO-3D RENDERER] Return index


def curve_shift_to(world_z): # [PSEUDO-3D RENDERER] Define curve_shift_to
    """Accumulate curve shift from the player segment to a target z position.""" # [PSEUDO-3D RENDERER] Docstring
    if not segments: # [PSEUDO-3D RENDERER] Check segments
        return 0.0 # [PSEUDO-3D RENDERER] Return 0

    start_idx = int(player["z"] / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [PSEUDO-3D RENDERER] Get start
    target_idx = segment_index_for_z(world_z) # [PSEUDO-3D RENDERER] Get target
    shift = 0.0 # [PSEUDO-3D RENDERER] Init shift
    idx = start_idx # [PSEUDO-3D RENDERER] Init idx
    steps = 0 # [PSEUDO-3D RENDERER] Init steps

    while idx != target_idx and steps <= DRAW_DISTANCE + 2: # [PSEUDO-3D RENDERER] Loop
        idx = (idx + 1) % TOTAL_SEGMENTS # [PSEUDO-3D RENDERER] Inc idx
        shift += segments[idx]["curve"] # [PSEUDO-3D RENDERER] Add curve
        steps += 1 # [PSEUDO-3D RENDERER] Inc steps

    return shift * CURVE_PROJECTION_SCALE # [PSEUDO-3D RENDERER] Return shift


def project_track_entity(track_x, height_offset, world_z): # [PSEUDO-3D RENDERER] Define project_track_entity
    """Project an object that sits on or beside the track surface.""" # [PSEUDO-3D RENDERER] Docstring
    seg = segments[segment_index_for_z(world_z)] # [PSEUDO-3D RENDERER] Get segment
    return project(track_x * ROAD_WIDTH, seg["y"] + height_offset, world_z, curve_shift_to(world_z)) # [PSEUDO-3D RENDERER] Return project

# ============================================================================= # [SECTION] Separator
# SETUP # [SECTION] Setup section start
# ============================================================================= # [SECTION] Separator

def setup_projection(): # [SETUP] Define setup_projection
    """Setup orthographic projection for 2D rendering.""" # [SETUP] Docstring
    glMatrixMode(GL_PROJECTION) # [SETUP] Set matrix mode
    glLoadIdentity() # [SETUP] Load identity
    glOrtho(0, WIDTH, 0, HEIGHT, 0, 1) # [SETUP] Set ortho
    glMatrixMode(GL_MODELVIEW) # [SETUP] Set matrix mode
    glLoadIdentity() # [SETUP] Load identity

# ============================================================================= # [SECTION] Separator
# DISPLAY FUNCTION # [SECTION] Display section start
# ============================================================================= # [SECTION] Separator

def display(): # [RENDER] Define display
    """Main rendering function.""" # [RENDER] Docstring
    global quit_requested # [RENDER] Declare global

    try: # [RENDER] Try block
        mix = day_night_mix() # [RENDER] Get mix
        palette = current_palette() # [RENDER] Get palette
        clear_color = (0.0, 0.0, 0.0) # [RENDER] Init color

        if game_state == "menu": # [RENDER] Check menu
            clear_color = (0.08, 0.08, 0.14) # [RENDER] Set menu color
        elif not quit_requested: # [RENDER] Check quit
            # Blend sky between day and night # [RENDER] Comment
            sky_day = palette.get("sky_day", (0.4, 0.6, 0.9)) # [RENDER] Get day
            sky_night = palette.get("sky_night", (0.1, 0.1, 0.25)) # [RENDER] Get night
            clear_color = lerp_color(sky_night, sky_day, mix) # [RENDER] Lerp color

        glClearColor(clear_color[0], clear_color[1], clear_color[2], 1.0) # [RENDER] Set clear color
        glClear(GL_COLOR_BUFFER_BIT) # [RENDER] Clear buffer
        setup_projection() # [RENDER] Setup projection

        if quit_requested: # [RENDER] Check quit
            glutSwapBuffers() # [RENDER] Swap buffers
            return # [RENDER] Return

        if game_state == "menu": # [RENDER] Check menu
            draw_menu() # [RENDER] Draw menu
            glutSwapBuffers() # [RENDER] Swap buffers
            return # [RENDER] Return

        # Render 3D scene # [RENDER] Comment
        draw_sky_and_backdrop(palette, mix) # [RENDER] Draw sky
        draw_road(palette, mix) # [RENDER] Draw road
        draw_finish_line() # [RENDER] Draw finish
        draw_boost_zones() # [RENDER] Draw boost

        draw_world_entities(palette) # [RENDER] Draw entities

        # Player car (only in TPP mode) # [RENDER] Comment
        if camera_mode == "tpp": # [RENDER] Check mode
            px = WIDTH * 0.5 + player["x"] * 140.0 # [RENDER] Calc X
            draw_player_boost_flame(px, 80.0) # [RENDER] Draw flame
            draw_car(px, 80.0, 2.8, (0.92, 0.20, 0.58), yaw=player_heading) # [RENDER] Draw car

        draw_particles() # [RENDER] Draw particles
        draw_boost_window_effects() # [RENDER] Draw boost effects

        # HUD and overlays # [RENDER] Comment
        draw_hud(mix) # [RENDER] Draw HUD
        draw_minimap() # [RENDER] Draw minimap

        if game_state == "countdown": # [RENDER] Check countdown
            draw_countdown() # [RENDER] Draw countdown
        elif game_state == "pause": # [RENDER] Check pause
            draw_pause_overlay() # [RENDER] Draw pause
        elif game_state == "finish" or race["done"]: # [RENDER] Check finish
            draw_finish_overlay() # [RENDER] Draw finish
        elif game_state == "crash": # [RENDER] Check crash
            draw_crash_overlay() # [RENDER] Draw crash

        if banner_timer > 0: # [RENDER] Check banner
            draw_banner() # [RENDER] Draw banner

        glutSwapBuffers() # [RENDER] Swap buffers

    except KeyboardInterrupt: # [RENDER] Except keyboard
        quit_requested = True # [RENDER] Set quit
        return # [RENDER] Return

# ============================================================================= # [SECTION] Separator
# RENDERING FUNCTIONS # [SECTION] Rendering section start
# ============================================================================= # [SECTION] Separator

def draw_sky_and_backdrop(palette, mix): # [RENDER] Define draw_sky_and_backdrop
    """ # [DAY/NIGHT CYCLE] Skybox & Atmospheric Gradient.
    Fulfills vertex-colored background requirement. # [DAY/NIGHT CYCLE] Comment
    Dynamic colors blend between day and night. # [DAY/NIGHT CYCLE] Comment
    """ # [DAY/NIGHT CYCLE] Docstring end
    sky_day = palette.get("sky_day", (0.4, 0.6, 0.9)) # [RENDER] Get day
    sky_night = palette.get("sky_night", (0.1, 0.1, 0.25)) # [RENDER] Get night

    # Sky gradient # [RENDER] Comment
    top_col = lerp_color(sky_night, sky_day, mix) # [RENDER] Lerp top
    bottom_day = lerp_color((0.65, 0.75, 0.9), sky_day, 0.2) # [RENDER] Lerp bottom day
    bottom_night = (0.12, 0.08, 0.18) # [RENDER] Set bottom night
    bottom_col = lerp_color(bottom_night, bottom_day, mix) # [RENDER] Lerp bottom

    gradient_quad(0, HEIGHT * 0.45, WIDTH, HEIGHT, bottom_col, top_col) # [RENDER] Draw gradient

    # Horizon glow # [RENDER] Comment
    glow_day = (0.85, 0.65, 0.45) # [RENDER] Set glow day
    glow_night = (0.15, 0.12, 0.2) # [RENDER] Set glow night
    glow = lerp_color(glow_night, glow_day, mix * 0.7) # [RENDER] Lerp glow
    gradient_quad(0, HEIGHT * 0.45, WIDTH, HEIGHT * 0.52, glow, bottom_col) # [RENDER] Draw glow

    # Skyline/buildings # [RENDER] Comment
    skyline = palette.get("skyline", (0.3, 0.3, 0.4)) # [RENDER] Get skyline
    building = palette.get("building", (0.4, 0.4, 0.5)) # [RENDER] Get building

    seg_index = int(player["z"] / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [RENDER] Get segment
    base_seg = segments[seg_index] # [RENDER] Get base seg
    horizon_shift = base_seg["curve"] * player["speed"] * 600.0 # [RENDER] Calc shift

    is_mountain_biome = level_name in ["DESERT", "MOUNTAIN", "CANYON"] # [RENDER] Check biome

    if is_mountain_biome: # [RENDER] Check mountain
        from OpenGL.GL import GL_TRIANGLES # [RENDER] Import triangles
        for i in range(15): # [RENDER] Loop mountains
            bx = ((i * 120) + horizon_shift * 0.2) % (WIDTH + 400) - 200 # [RENDER] Calc X
            bw = 150 + (i % 3) * 80 # [RENDER] Calc width
            bh = 120 + (i % 5) * 60 # [RENDER] Calc height
            col = lerp_color((0.1, 0.05, 0.1), skyline, mix) # [RENDER] Lerp color
            glColor3f(col[0], col[1], col[2]) # [RENDER] Set color
            glBegin(GL_TRIANGLES) # [RENDER] Begin triangles
            glVertex2f(bx - bw*0.5, HEIGHT * 0.45) # [RENDER] Vertex 1
            glVertex2f(bx + bw*0.5, HEIGHT * 0.45) # [RENDER] Vertex 2
            glVertex2f(bx, HEIGHT * 0.45 + bh) # [RENDER] Vertex 3
            glEnd() # [RENDER] End triangles
    else: # [RENDER] Else city
        # Draw buildings # [RENDER] Comment
        for i in range(20): # [RENDER] Loop buildings
            bx = ((i * 55) + horizon_shift * 0.35) % (WIDTH + 200) - 100 # [RENDER] Calc X
            bw = 28 + (i % 6) * 12 # [RENDER] Calc width
            bh = 30 + (i % 8) * 18 # [RENDER] Calc height

            # Building body # [RENDER] Comment
            col = lerp_color((0.05, 0.05, 0.08), skyline, mix) # [RENDER] Lerp color
            quad(bx, HEIGHT * 0.45, bx + bw, HEIGHT * 0.45 + bh, col) # [RENDER] Draw body

            # Windows (lit at night) # [RENDER] Comment
            if atmosphere["is_night"]: # [RENDER] Check night
                win_col = (0.95, 0.9, 0.5) if (i + seg_index) % 4 == 0 else (0.3, 0.25, 0.15) # [RENDER] Set win color
                for wy in range(5, int(bh) - 10, 10): # [RENDER] Loop Y
                    for wx in range(5, int(bw) - 5, 8): # [RENDER] Loop X
                        if (i + wx + wy) % 3 != 0: # [RENDER] Check pattern
                            quad(bx + wx, HEIGHT * 0.45 + wy, bx + wx + 4, HEIGHT * 0.45 + wy + 6, win_col) # [RENDER] Draw win

def draw_road(palette, mix): # [PSEUDO-3D RENDERER] Define draw_road
    """Draw the pseudo-3D road using trapezoid segments.""" # [PSEUDO-3D RENDERER] Docstring
    seg_index = int(player["z"] / SEGMENT_LENGTH) # [PSEUDO-3D RENDERER] Get index
    projected = [] # [PSEUDO-3D RENDERER] Init list
    curve_acc = 0.0 # [PSEUDO-3D RENDERER] Init curve

    for n in range(DRAW_DISTANCE + 1): # [PSEUDO-3D RENDERER] Loop distance
        idx = (seg_index + n) % TOTAL_SEGMENTS # [PSEUDO-3D RENDERER] Calc idx
        seg = segments[idx] # [PSEUDO-3D RENDERER] Get seg
        world_z = seg["z"] # [PSEUDO-3D RENDERER] Get Z
        if idx < seg_index: # [PSEUDO-3D RENDERER] Check wrap
            world_z += TRACK_LENGTH # [PSEUDO-3D RENDERER] Add length
        curve_acc += seg["curve"] # [PSEUDO-3D RENDERER] Add curve
        p = project(0.0, seg["y"], world_z, curve_acc * CURVE_PROJECTION_SCALE) # [PSEUDO-3D RENDERER] Project
        if p is not None: # [PSEUDO-3D RENDERER] Check valid
            p["seg"] = seg # [PSEUDO-3D RENDERER] Store seg
            p["idx"] = idx # [PSEUDO-3D RENDERER] Store idx
            projected.append(p) # [PSEUDO-3D RENDERER] Append

    clip_y = HEIGHT # [PSEUDO-3D RENDERER] Init clip
    for i in range(len(projected) - 1, 0, -1): # [PSEUDO-3D RENDERER] Loop back
        p1 = projected[i] # [PSEUDO-3D RENDERER] Get p1
        p2 = projected[i - 1] # [PSEUDO-3D RENDERER] Get p2
        if p2["y"] >= clip_y: # [PSEUDO-3D RENDERER] Check clip
            continue # [PSEUDO-3D RENDERER] Skip
        clip_y = p2["y"] # [PSEUDO-3D RENDERER] Set clip
        c_light = p2["seg"]["color_light"] # [PSEUDO-3D RENDERER] Get light

        # Grass # [PSEUDO-3D RENDERER] Comment
        grass_key = "grass1" if c_light else "grass2" # [PSEUDO-3D RENDERER] Get key
        grass = palette.get(grass_key, (0.3, 0.7, 0.3)) # [PSEUDO-3D RENDERER] Get color
        grass = lerp_color((grass[0] * 0.4, grass[1] * 0.4, grass[2] * 0.45), grass, mix) # [PSEUDO-3D RENDERER] Lerp
        quad(0, p2["y"], WIDTH, p1["y"], grass) # [PSEUDO-3D RENDERER] Draw grass

        # Rumble strip # [PSEUDO-3D RENDERER] Comment
        rumble_key = "rumble_l" if c_light else "rumble_d" # [PSEUDO-3D RENDERER] Get key
        rumble = palette.get(rumble_key, (0.9, 0.9, 0.9)) # [PSEUDO-3D RENDERER] Get color
        rw1 = p1["w"] * 1.18 # [PSEUDO-3D RENDERER] Calc w1
        rw2 = p2["w"] * 1.18 # [PSEUDO-3D RENDERER] Calc w2
        trapezoid(p1["x"], p1["y"], rw1, p2["x"], p2["y"], rw2, rumble) # [PSEUDO-3D RENDERER] Draw rumble

        # Road surface # [PSEUDO-3D RENDERER] Comment
        road_key = "road1" if c_light else "road2" # [PSEUDO-3D RENDERER] Get key
        road = palette.get(road_key, (0.5, 0.5, 0.5)) # [PSEUDO-3D RENDERER] Get color
        road = lerp_color((road[0] * 0.5, road[1] * 0.5, road[2] * 0.55), road, mix) # [PSEUDO-3D RENDERER] Lerp
        trapezoid(p1["x"], p1["y"], p1["w"], p2["x"], p2["y"], p2["w"], road) # [PSEUDO-3D RENDERER] Draw road

        # Center line (dashed, speed-dependent) # [PSEUDO-3D RENDERER] Comment
        speed_ratio = clamp(player["speed"] / MAX_SPEED, 0.0, 1.0) # [PSEUDO-3D RENDERER] Calc ratio
        dash_period = max(4, int(10 - speed_ratio * 5)) # [PSEUDO-3D RENDERER] Calc period
        z_phase = int(camera["z"] / SEGMENT_LENGTH) % dash_period # [PSEUDO-3D RENDERER] Calc phase
        if ((p2["idx"] + z_phase) % dash_period) < (dash_period // 2): # [PSEUDO-3D RENDERER] Check dash
            lw1 = p1["w"] * 0.04 # [PSEUDO-3D RENDERER] Calc w1
            lw2 = p2["w"] * 0.04 # [PSEUDO-3D RENDERER] Calc w2
            lane = (0.92, 0.92, 0.78) if c_light else (0.72, 0.72, 0.58) # [PSEUDO-3D RENDERER] Get color
            trapezoid(p1["x"], p1["y"], lw1, p2["x"], p2["y"], lw2, lane) # [PSEUDO-3D RENDERER] Draw line

def draw_boost_zones(): # [BOOST SYSTEM] Define draw_boost_zones
    """Draw turbo boost zones on the track.""" # [BOOST SYSTEM] Docstring
    for bz0, bz1 in boost_zones: # [BOOST SYSTEM] Loop zones
        start_idx = int(bz0 / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [BOOST SYSTEM] Get start
        end_idx = int(bz1 / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [BOOST SYSTEM] Get end
        idx = start_idx # [BOOST SYSTEM] Init idx
        safety = 0 # [BOOST SYSTEM] Init safety

        while True: # [BOOST SYSTEM] Loop
            next_idx = (idx + 1) % TOTAL_SEGMENTS # [BOOST SYSTEM] Get next
            seg1 = segments[idx] # [BOOST SYSTEM] Get seg1
            seg2 = segments[next_idx] # [BOOST SYSTEM] Get seg2
            z1 = seg1["z"] # [BOOST SYSTEM] Get z1
            z2 = seg2["z"] # [BOOST SYSTEM] Get z2
            if idx < int(player["z"] / SEGMENT_LENGTH): # [BOOST SYSTEM] Check wrap
                z1 += TRACK_LENGTH # [BOOST SYSTEM] Add length
            if next_idx < int(player["z"] / SEGMENT_LENGTH): # [BOOST SYSTEM] Check wrap
                z2 += TRACK_LENGTH # [BOOST SYSTEM] Add length

            p1 = project(0.0, seg1["y"] + 5.0, z1, curve_shift_to(z1)) # [BOOST SYSTEM] Project 1
            p2 = project(0.0, seg2["y"] + 5.0, z2, curve_shift_to(z2)) # [BOOST SYSTEM] Project 2

            if p1 and p2 and 0 < p1["y"] < HEIGHT and 0 < p2["y"] < HEIGHT: # [BOOST SYSTEM] Check valid
                boost_col = current_palette().get("boost", (0.2, 0.8, 0.9)) # [BOOST SYSTEM] Get color
                trapezoid(p1["x"], p1["y"], p1["w"] * 0.6, p2["x"], p2["y"], p2["w"] * 0.6, boost_col) # [BOOST SYSTEM] Draw

            if idx == end_idx: # [BOOST SYSTEM] Check end
                break # [BOOST SYSTEM] Break
            idx = next_idx # [BOOST SYSTEM] Inc idx
            safety += 1 # [BOOST SYSTEM] Inc safety
            if safety > 10: # [BOOST SYSTEM] Check safety
                break # [BOOST SYSTEM] Break


def draw_finish_line(): # [RENDER] Define draw_finish_line
    """Draw a checkered start/finish line across the road (BLACK AND WHITE).""" # [RENDER] Docstring
    if not segments: # [RENDER] Check segments
        return # [RENDER] Return

    line_z = TRACK_LENGTH if player["z"] > TRACK_LENGTH * 0.72 else 0.0 # [RENDER] Calc Z
    if player["z"] < TRACK_LENGTH * 0.12: # [RENDER] Check start
        line_z = 0.0 # [RENDER] Set Z

    p1 = project(0.0, segments[0]["y"] + 3.0, line_z, curve_shift_to(line_z)) # [RENDER] Project 1
    p2 = project(0.0, segments[1]["y"] + 3.0, line_z + SEGMENT_LENGTH * 0.4, curve_shift_to(line_z + SEGMENT_LENGTH * 0.4)) # [RENDER] Project 2
    # Ground checkered line # [RENDER] Comment
    if p1 and p2 and p1["y"] > 0 and p2["y"] > 0 and p1["y"] < HEIGHT and p2["y"] < HEIGHT: # [RENDER] Check valid
        cols = 12 # [RENDER] Set cols
        for col_idx in range(cols): # [RENDER] Loop cols
            t0 = col_idx / float(cols) # [RENDER] Calc t0
            t1 = (col_idx + 1) / float(cols) # [RENDER] Calc t1
            x1l = p1["x"] - p1["w"] + (2.0 * p1["w"] * t0) # [RENDER] Calc x1l
            x1r = p1["x"] - p1["w"] + (2.0 * p1["w"] * t1) # [RENDER] Calc x1r
            x2l = p2["x"] - p2["w"] + (2.0 * p2["w"] * t0) # [RENDER] Calc x2l
            x2r = p2["x"] - p2["w"] + (2.0 * p2["w"] * t1) # [RENDER] Calc x2r
            col = (0.96, 0.96, 0.96) if col_idx % 2 == 0 else (0.08, 0.08, 0.08) # [RENDER] Get color
            glColor3f(col[0], col[1], col[2]) # [RENDER] Set color
            glBegin(GL_QUADS) # [RENDER] Begin quads
            glVertex2f(x1l, p1["y"]) # [RENDER] Vertex 1
            glVertex2f(x1r, p1["y"]) # [RENDER] Vertex 2
            glVertex2f(x2r, p2["y"]) # [RENDER] Vertex 3
            glVertex2f(x2l, p2["y"]) # [RENDER] Vertex 4
            glEnd() # [RENDER] End quads

    # Overhead Arch # [RENDER] Comment
    p_top1 = project(0.0, segments[0]["y"] + 1400.0, line_z, curve_shift_to(line_z)) # [RENDER] Project top
    
    if p1 and p_top1 and p1["y"] > 0 and p1["y"] < HEIGHT: # [RENDER] Check valid
        pillar_w = max(4.0, p1["w"] * 0.12) # [RENDER] Calc width
        # Left pillar # [RENDER] Comment
        quad(p1["x"] - p1["w"] * 1.3 - pillar_w, p1["y"], p1["x"] - p1["w"] * 1.3 + pillar_w, p_top1["y"], (0.85, 0.15, 0.15)) # [RENDER] Draw L
        # Right pillar # [RENDER] Comment
        quad(p1["x"] + p1["w"] * 1.3 - pillar_w, p1["y"], p1["x"] + p1["w"] * 1.3 + pillar_w, p_top1["y"], (0.85, 0.15, 0.15)) # [RENDER] Draw R

        beam_h = max(15.0, p1["w"] * 0.25) # [RENDER] Calc height
        cols = 14 # [RENDER] Set cols
        for col_idx in range(cols): # [RENDER] Loop cols
            t0 = col_idx / float(cols) # [RENDER] Calc t0
            t1 = (col_idx + 1) / float(cols) # [RENDER] Calc t1
            x1l = p_top1["x"] - p_top1["w"] * 1.4 + (2.8 * p_top1["w"] * t0) # [RENDER] Calc x1l
            x1r = p_top1["x"] - p_top1["w"] * 1.4 + (2.8 * p_top1["w"] * t1) # [RENDER] Calc x1r
            col = (0.96, 0.96, 0.96) if col_idx % 2 == 0 else (0.08, 0.08, 0.08) # [RENDER] Get color
            quad(x1l, p_top1["y"] - beam_h, x1r, p_top1["y"], col) # [RENDER] Draw beam

def collect_visible_entities(palette): # [RENDER] Define collect_visible_entities
    """Collect and depth-sort world entities for painter-style rendering.""" # [RENDER] Docstring
    token_col = palette.get("token", (0.95, 0.8, 0.1)) # [RENDER] Get token color
    prop_colors = [ # [RENDER] Prop colors start
        (0.15, 0.6, 0.18),   # tree # [RENDER] Tree color
        (0.22, 0.55, 0.20),  # bush # [RENDER] Bush color
        (0.9, 0.2, 0.2),     # sign # [RENDER] Sign color
        (0.55, 0.5, 0.45),   # rock # [RENDER] Rock color
        (0.4, 0.4, 0.5),     # building # [RENDER] Building color
    ] # [RENDER] Prop colors end
    entities = [] # [RENDER] Init entities

    for item in tokens: # [RENDER] Loop tokens
        if item["taken"]: # [RENDER] Check taken
            continue # [RENDER] Skip
        iz = item["z"] # [RENDER] Get Z
        if iz < player["z"]: # [RENDER] Check wrap
            iz += TRACK_LENGTH # [RENDER] Add length
        dz = iz - player["z"] # [RENDER] Calc dz
        if dz > DRAW_DISTANCE * SEGMENT_LENGTH * 0.5 or dz < 0: # [RENDER] Check distance
            continue # [RENDER] Skip

        p = project_track_entity(item["x"], 50.0, iz) # [RENDER] Project
        if p and 0 < p["y"] < HEIGHT: # [RENDER] Check valid
            entities.append({ # [RENDER] Append entity
                "kind": "token", # [RENDER] Set kind
                "dz": dz, # [RENDER] Set dz
                "p": p, # [RENDER] Set p
                "anim_offset": item["anim_offset"], # [RENDER] Set anim
                "token_col": token_col, # [RENDER] Set color
            }) # [RENDER] End append

    for prop in props: # [RENDER] Loop props
        iz = prop["z"] # [RENDER] Get Z
        if iz < player["z"]: # [RENDER] Check wrap
            iz += TRACK_LENGTH # [RENDER] Add length
        dz = iz - player["z"] # [RENDER] Calc dz
        if dz > DRAW_DISTANCE * SEGMENT_LENGTH * 0.4 or dz < 0: # [RENDER] Check distance
            continue # [RENDER] Skip

        p = project_track_entity(prop["x"], 25.0, iz) # [RENDER] Project
        if p and 0 < p["y"] < HEIGHT: # [RENDER] Check valid
            col = prop_colors[prop["kind"] % len(prop_colors)] # [RENDER] Get color
            entities.append({ # [RENDER] Append entity
                "kind": "prop", # [RENDER] Set kind
                "dz": dz, # [RENDER] Set dz
                "p": p, # [RENDER] Set p
                "prop_kind": prop["kind"], # [RENDER] Set kind
                "color": col, # [RENDER] Set color
            }) # [RENDER] End append

    for ai in opponents: # [RENDER] Loop AI
        iz = ai["z"] # [RENDER] Get Z
        if iz < player["z"]: # [RENDER] Check wrap
            iz += TRACK_LENGTH # [RENDER] Add length
        dz = iz - player["z"] # [RENDER] Calc dz
        if dz > DRAW_DISTANCE * SEGMENT_LENGTH * 0.6 or dz < 0: # [RENDER] Check distance
            continue # [RENDER] Skip

        p = project_track_entity(ai["x"], 0.0, iz) # [RENDER] Project
        if p and 0 < p["y"] < HEIGHT: # [RENDER] Check valid
            entities.append({ # [RENDER] Append entity
                "kind": "opponent", # [RENDER] Set kind
                "dz": dz, # [RENDER] Set dz
                "p": p, # [RENDER] Set p
                "color": ai["color"], # [RENDER] Set color
            }) # [RENDER] End append

    ghost = ghost_position() # [RENDER] Get ghost
    if ghost is not None: # [RENDER] Check ghost
        gs, gx = ghost # [RENDER] Unpack
        iz = gs # [RENDER] Set Z
        if iz < player["z"]: # [RENDER] Check wrap
            iz += TRACK_LENGTH # [RENDER] Add length
        dz = iz - player["z"] # [RENDER] Calc dz
        if 0 <= dz <= DRAW_DISTANCE * SEGMENT_LENGTH * 0.5: # [RENDER] Check distance
            p = project_track_entity(gx, 0.0, iz) # [RENDER] Project
            if p and 0 < p["y"] < HEIGHT: # [RENDER] Check valid
                entities.append({ # [RENDER] Append entity
                    "kind": "ghost", # [RENDER] Set kind
                    "dz": dz, # [RENDER] Set dz
                    "p": p, # [RENDER] Set p
                    "color": (0.3, 0.85, 0.95), # [RENDER] Set color
                }) # [RENDER] End append

    entities.sort(key=lambda ent: ent["dz"], reverse=True) # [RENDER] Sort entities
    return entities # [RENDER] Return entities

def draw_world_entities(palette): # [RENDER] Define draw_world_entities
    """Draw tokens, props, opponents, and ghost back-to-front.""" # [RENDER] Docstring
    for ent in collect_visible_entities(palette): # [RENDER] Loop entities
        p = ent["p"] # [RENDER] Get p
        if ent["kind"] == "token": # [RENDER] Check token
            s = max(12.0, p["scale"] * 36000.0) # [RENDER] Calc size
            token_col = ent["token_col"] # [RENDER] Get color
            anim = math.sin(world_time * 0.4 + ent["anim_offset"]) * 0.2 + 0.8 # [RENDER] Calc anim
            col = (token_col[0] * anim, token_col[1] * anim, token_col[2] * anim) # [RENDER] Lerp color
            cx, cy = p["x"], p["y"] + s * 0.3 # [RENDER] Calc coords
            spin = max(0.1, abs(math.sin(world_time * 2.0 + ent["anim_offset"]))) # [RENDER] Calc spin
            draw_circle_outline(cx, cy, s * 0.4 * spin, col, segments=12, radius_y=s * 0.4) # [RENDER] Draw token
            if s > 20.0: # [RENDER] Check size
                draw_text(cx - s * 0.25, cy + s * 0.65, max(1.0, s * 0.08), "10", (0.98, 0.95, 0.78)) # [RENDER] Draw text
            continue # [RENDER] Continue

        if ent["kind"] == "prop": # [RENDER] Check prop
            s = max(3.5, p["scale"] * 14000.0) # [RENDER] Calc size
            col = ent["color"] # [RENDER] Get color
            prop_kind = ent["prop_kind"] # [RENDER] Get kind
            if prop_kind == 0:  # Tree # [RENDER] Check tree
                trunk_w = s * 0.15 # [RENDER] Calc width
                quad(p["x"] - trunk_w, p["y"], p["x"] + trunk_w, p["y"] + s * 0.6, (0.45, 0.3, 0.15)) # [RENDER] Draw trunk
                quad(p["x"] - s * 0.45, p["y"] + s * 0.4, p["x"] + s * 0.45, p["y"] + s * 1.5, col) # [RENDER] Draw leaves
            elif prop_kind == 1:  # Bush # [RENDER] Check bush
                quad(p["x"] - s * 0.5, p["y"], p["x"] + s * 0.5, p["y"] + s * 0.6, col) # [RENDER] Draw bush
                quad(p["x"] - s * 0.3, p["y"] + s * 0.2, p["x"] + s * 0.3, p["y"] + s * 0.75, (0.18, 0.46, 0.16)) # [RENDER] Draw detail
            elif prop_kind == 2:  # Sign # [RENDER] Check sign
                pw = s * 0.08 # [RENDER] Calc width
                quad(p["x"] - pw, p["y"], p["x"] + pw, p["y"] + s * 0.8, (0.55, 0.5, 0.45)) # [RENDER] Draw post
                quad(p["x"] - s * 0.3, p["y"] + s * 0.6, p["x"] + s * 0.3, p["y"] + s * 1.1, col) # [RENDER] Draw board
            elif prop_kind == 3:  # Rock # [RENDER] Check rock
                quad(p["x"] - s * 0.35, p["y"], p["x"] + s * 0.35, p["y"] + s * 0.7, col) # [RENDER] Draw rock
            else:  # Building # [RENDER] Else building
                quad(p["x"] - s * 0.5, p["y"], p["x"] + s * 0.5, p["y"] + s * 1.2, col) # [RENDER] Draw building
                if not atmosphere["is_night"]: # [RENDER] Check day
                    for wx in range(-3, 4): # [RENDER] Loop X
                        for wy in range(2, 10, 3): # [RENDER] Loop Y
                            if (wx + wy) % 2 == 0: # [RENDER] Check pattern
                                quad(p["x"] + wx * s * 0.12, p["y"] + wy * s * 0.1, # [RENDER] Draw win
                                     p["x"] + (wx + 1) * s * 0.12, p["y"] + (wy + 2) * s * 0.1, (0.3, 0.35, 0.4)) # [RENDER] Draw win
            continue # [RENDER] Continue

        car_scale = max(0.24, p["w"] * 0.016) # [RENDER] Calc scale
        draw_car(p["x"], p["y"], car_scale, ent["color"]) # [RENDER] Draw car


def draw_player_boost_flame(px, py): # [BOOST SYSTEM] Define draw_player_boost_flame
    """Draw blue boost flames behind the player car (TPP and FPP).""" # [BOOST SYSTEM] Docstring
    if boost_active_timer <= 0.0: # [BOOST SYSTEM] Check timer
        return # [BOOST SYSTEM] Return

    pulse = 0.7 + 0.3 * math.sin(world_time * 0.7) # [BOOST SYSTEM] Calc pulse
    flame_outer = (0.18, 0.55 * pulse, 0.98) # [BOOST SYSTEM] Set outer color
    flame_inner = (0.82, 0.94, 1.0) # [BOOST SYSTEM] Set inner color

    # Adjust position for FPP mode # [BOOST SYSTEM] Comment
    flame_y_offset = 0.0 if camera_mode == "tpp" else -15.0 # [BOOST SYSTEM] Set offset

    for side in (-1.0, 1.0): # [BOOST SYSTEM] Loop sides
        offset = side * 18.0 # [BOOST SYSTEM] Calc offset
        trapezoid(px + offset, py + 28.0 + flame_y_offset, 5.0, # [BOOST SYSTEM] Draw outer
                  px + offset, py - 18.0 - pulse * 12.0 + flame_y_offset, 12.0, flame_outer) # [BOOST SYSTEM] Draw outer
        trapezoid(px + offset, py + 24.0 + flame_y_offset, 2.5, # [BOOST SYSTEM] Draw inner
                  px + offset, py - 10.0 - pulse * 10.0 + flame_y_offset, 5.5, flame_inner) # [BOOST SYSTEM] Draw inner


def draw_boost_window_effects(): # [BOOST SYSTEM] Define draw_boost_window_effects
    """Draw full-screen speed streaks and a bottom glow while boosting.""" # [BOOST SYSTEM] Docstring
    if boost_active_timer <= 0.0: # [BOOST SYSTEM] Check timer
        return # [BOOST SYSTEM] Return

    streaks = 18  # More streaks for better effect # [BOOST SYSTEM] Set count
    base_col = (0.18, 0.55, 0.95) # [BOOST SYSTEM] Set base color
    hot_col = (0.72, 0.9, 1.0) # [BOOST SYSTEM] Set hot color
    center_x = WIDTH * 0.5 # [BOOST SYSTEM] Calc center
    base_y = 90 if camera_mode == "tpp" else 55 # [BOOST SYSTEM] Set base Y

    for i in range(streaks): # [BOOST SYSTEM] Loop streaks
        frac = i / float(max(1, streaks - 1)) # [BOOST SYSTEM] Calc frac
        lateral = (frac - 0.5) * WIDTH * 0.95 # [BOOST SYSTEM] Calc lateral
        wobble = math.sin(world_time * 0.08 + i) * 20.0 # [BOOST SYSTEM] Calc wobble
        x1 = center_x + lateral * 0.08 # [BOOST SYSTEM] Calc x1
        x2 = center_x + lateral + wobble # [BOOST SYSTEM] Calc x2
        y1 = base_y + frac * HEIGHT * 0.2 # [BOOST SYSTEM] Calc y1
        y2 = HEIGHT * 0.25 + frac * HEIGHT * 0.75 # [BOOST SYSTEM] Calc y2
        col = lerp_color(base_col, hot_col, 1.0 - abs(frac - 0.5) * 1.4) # [BOOST SYSTEM] Lerp color
        line(x1, y1, x2, y2, col) # [BOOST SYSTEM] Draw line

    glow_w = 140 if camera_mode == "tpp" else 220 # [BOOST SYSTEM] Calc width
    quad(center_x - glow_w, 0, center_x + glow_w, 50, (0.10, 0.25, 0.48)) # [BOOST SYSTEM] Draw glow 1
    quad(center_x - glow_w * 0.45, 0, center_x + glow_w * 0.45, 36, (0.35, 0.72, 0.98)) # [BOOST SYSTEM] Draw glow 2

def draw_particles(): # [PARTICLE SYSTEM] Define draw_particles
    """ # [PARTICLE SYSTEM] Particle System - Tire smoke during drifts.
    Particles are drawn last to appear over car and road. # [PARTICLE SYSTEM] Comment
    """ # [PARTICLE SYSTEM] Docstring end
    palette = current_palette() # [PARTICLE SYSTEM] Get palette
    mix = day_night_mix() # [PARTICLE SYSTEM] Get mix

    # Background color for smoke blending # [PARTICLE SYSTEM] Comment
    road_key = "road1" # [PARTICLE SYSTEM] Set key
    road = palette.get(road_key, (0.5, 0.5, 0.5)) # [PARTICLE SYSTEM] Get color
    road = lerp_color((road[0] * 0.5, road[1] * 0.5, road[2] * 0.55), road, mix) # [PARTICLE SYSTEM] Lerp

    fresh_smoke = (0.65, 0.65, 0.68) # [PARTICLE SYSTEM] Set smoke color

    for puff in particles: # [PARTICLE SYSTEM] Loop particles
        s = puff["s"] # [PARTICLE SYSTEM] Get size
        fade = clamp(puff["life"] / 0.7, 0.0, 1.0) # [PARTICLE SYSTEM] Calc fade
        
        if puff.get("type") == "fire": # [PARTICLE SYSTEM] Check fire
            if fade > 0.6: # [PARTICLE SYSTEM] Check fade
                col = (1.0, 0.9, 0.1)  # Yellow # [PARTICLE SYSTEM] Set color
            elif fade > 0.3: # [PARTICLE SYSTEM] Check fade
                col = (0.9, 0.3, 0.05) # Orange/Red # [PARTICLE SYSTEM] Set color
            else: # [PARTICLE SYSTEM] Else
                col = (0.5, 0.1, 0.05) # Dark red # [PARTICLE SYSTEM] Set color
            col = lerp_color(road, col, clamp(fade * 1.5, 0.0, 1.0)) # [PARTICLE SYSTEM] Lerp
        else: # [PARTICLE SYSTEM] Else smoke
            col = lerp_color(road, fresh_smoke, fade * 0.8) # [PARTICLE SYSTEM] Lerp
            
        quad(puff["x"] - s, puff["y"] - s * 0.75, puff["x"] + s, puff["y"] + s * 0.75, col) # [PARTICLE SYSTEM] Draw

def spawn_drift_particles(lateral_delta): # [PARTICLE SYSTEM] Define spawn_drift_particles
    """ # [PARTICLE SYSTEM] Spawn tire smoke particles during drifts.
    Triggered when speed > 35 and lateral movement detected. # [PARTICLE SYSTEM] Comment
    """ # [PARTICLE SYSTEM] Docstring end
    if player["speed"] <= 28.0 or abs(lateral_delta) <= 0.01: # [PARTICLE SYSTEM] Check conditions
        return # [PARTICLE SYSTEM] Return

    global drift_combo, drift_score, max_drift_combo # [PARTICLE SYSTEM] Globals

    base_x = WIDTH * 0.5 + player["x"] * 140.0 # [PARTICLE SYSTEM] Calc X
    base_y = 70.0 if camera_mode == "tpp" else 55.0 # [PARTICLE SYSTEM] Calc Y
    slide_push = clamp(lateral_delta * -450.0, -40.0, 40.0) # [PARTICLE SYSTEM] Calc push

    # Increase drift combo # [PARTICLE SYSTEM] Comment
    drift_combo += 1 # [PARTICLE SYSTEM] Inc combo
    drift_score += drift_combo * 14 # [PARTICLE SYSTEM] Add score
    max_drift_combo = max(max_drift_combo, drift_combo) # [PARTICLE SYSTEM] Update max

    for side in (-1.0, 1.0): # [PARTICLE SYSTEM] Loop sides
        particles.append({ # [PARTICLE SYSTEM] Append particle
            "x": base_x + side * 28.0 + random.uniform(-8.0, 8.0), # [PARTICLE SYSTEM] Set X
            "y": base_y + random.uniform(-4.0, 8.0), # [PARTICLE SYSTEM] Set Y
            "vx": slide_push + random.uniform(-16.0, 16.0), # [PARTICLE SYSTEM] Set VX
            "vy": random.uniform(20.0, 38.0), # [PARTICLE SYSTEM] Set VY
            "s": random.uniform(2.5, 5.0), # [PARTICLE SYSTEM] Set size
            "life": random.uniform(0.35, 0.75), # [PARTICLE SYSTEM] Set life
        }) # [PARTICLE SYSTEM] End append


def draw_hud(mix): # [HUD & UI] Define draw_hud
    """ # [HUD & UI] Retro arcade HUD strip closely matching reference proportions.
    """ # [HUD & UI] Docstring end
    # Top-middle race timer # [HUD & UI] Comment
    global race_frame # [HUD & UI] Global
    elapsed_sec = race_frame / 60.0 # [HUD & UI] Calc elapsed
    mins = int(elapsed_sec // 60) # [HUD & UI] Calc mins
    secs = int(elapsed_sec % 60) # [HUD & UI] Calc secs
    ms = int((elapsed_sec * 100) % 100) # [HUD & UI] Calc ms
    timer_str = f"TIME {mins:02d}:{secs:02d}.{ms:02d}" # [HUD & UI] Format string
    
    timer_w = len(timer_str) * 15 # [HUD & UI] Calc width
    quad(WIDTH * 0.5 - timer_w/2 - 20, HEIGHT - 50, WIDTH * 0.5 + timer_w/2 + 20, HEIGHT - 10, (0.05, 0.05, 0.08)) # [HUD & UI] Draw bg
    quad(WIDTH * 0.5 - timer_w/2 - 17, HEIGHT - 47, WIDTH * 0.5 + timer_w/2 + 17, HEIGHT - 13, (0.1, 0.1, 0.15)) # [HUD & UI] Draw frame
    draw_text(WIDTH * 0.5 - timer_w/2, HEIGHT - 38, 2.0, timer_str, (0.98, 0.88, 0.12)) # [HUD & UI] Draw text

    hud_w = 780 # [HUD & UI] Set width
    hud_h = 46 # [HUD & UI] Set height
    x0 = (WIDTH - hud_w) * 0.5 # [HUD & UI] Calc X0
    y0 = 10 # [HUD & UI] Set Y0
    x1 = x0 + hud_w # [HUD & UI] Calc X1
    y1 = y0 + hud_h # [HUD & UI] Calc Y1

    # Outer frame + thin bright border + dark panel. # [HUD & UI] Comment
    quad(x0 - 3, y0 - 3, x1 + 3, y1 + 3, (0.62, 0.62, 0.67)) # [HUD & UI] Draw outer
    quad(x0 - 1, y0 - 1, x1 + 1, y1 + 1, (0.93, 0.93, 0.96)) # [HUD & UI] Draw border
    quad(x0, y0, x1, y1, (0.01, 0.01, 0.03)) # [HUD & UI] Draw panel
    quad(x0 + 2, y0 + 2, x1 - 2, y1 - 2, (0.06, 0.06, 0.09)) # [HUD & UI] Draw inner

    speed_mph = int(player["speed"] * 3.0) # [HUD & UI] Calc speed
    if speed_mph <= 10: gear = 1 # [HUD & UI] Set gear
    elif speed_mph <= 20: gear = 2 # [HUD & UI] Set gear
    elif speed_mph <= 40: gear = 3 # [HUD & UI] Set gear
    elif speed_mph <= 70: gear = 4 # [HUD & UI] Set gear
    elif speed_mph <= 100: gear = 5 # [HUD & UI] Set gear
    else: gear = 6 # [HUD & UI] Set gear
    
    pos = player_position() # [HUD & UI] Get position
    current_lap = min(race["laps"] + 1, race["max_laps"]) # [HUD & UI] Calc lap
    token_goal = 20 # [HUD & UI] Set goal
    token_count = clamp(score["tokens"], 0, token_goal) # [HUD & UI] Clamp tokens

    # Left rank plate (compact, like reference). # [HUD & UI] Comment
    lx0, lx1 = x0 + 8, x0 + 126 # [HUD & UI] Set coords
    ly0, ly1 = y0 + 6, y1 - 6 # [HUD & UI] Set coords
    quad(lx0, ly0, lx1, ly1, (0.86, 0.86, 0.9)) # [HUD & UI] Draw plate
    quad(lx0 + 2, ly0 + 2, lx1 - 2, ly1 - 2, (0.03, 0.03, 0.05)) # [HUD & UI] Draw inner
    
    draw_number(lx0 + 40, ly0 + 3, 4.0, pos, 1, (0.98, 0.98, 0.98)) # [HUD & UI] Draw number
    suffix = "TH" # [HUD & UI] Set suffix
    if pos == 1: suffix = "ST" # [HUD & UI] Set suffix
    elif pos == 2: suffix = "ND" # [HUD & UI] Set suffix
    elif pos == 3: suffix = "RD" # [HUD & UI] Set suffix
    draw_text(lx0 + 68, ly0 + 10, 2.0, suffix, (0.98, 0.98, 0.98)) # [HUD & UI] Draw suffix

    # Center icons and stacked counters. # [HUD & UI] Comment
    cx = lx1 + 18 # [HUD & UI] Calc X
    iy_top = y0 + 28 # [HUD & UI] Set Y
    iy_mid = y0 + 14 # [HUD & UI] Set Y
    iy_bot = y0 # [HUD & UI] Set Y

    # Top pink car-like icon. # [HUD & UI] Comment
    quad(cx, iy_top, cx + 20, iy_top + 7, (0.95, 0.35, 0.75)) # [HUD & UI] Draw icon
    quad(cx + 3, iy_top + 7, cx + 17, iy_top + 10, (0.95, 0.35, 0.75)) # [HUD & UI] Draw icon
    draw_text(cx + 30, iy_top - 1, 1.3, f"L:{current_lap}/{race['max_laps']}", (0.98, 0.98, 0.98)) # [HUD & UI] Draw text

    # Mid token icon. # [HUD & UI] Comment
    quad(cx + 2, iy_mid + 1, cx + 12, iy_mid + 11, (0.95, 0.86, 0.18)) # [HUD & UI] Draw icon
    quad(cx + 5, iy_mid + 4, cx + 9, iy_mid + 8, (0.72, 0.18, 0.62)) # [HUD & UI] Draw icon
    draw_text(cx + 30, iy_mid, 1.3, f"T:{score['tokens']}", (0.98, 0.98, 0.98)) # [HUD & UI] Draw text
    
    # Bottom lives icon. # [HUD & UI] Comment
    lives = min(5, score["tokens"] // 30) # [HUD & UI] Calc lives
    quad(cx + 2, iy_bot + 1, cx + 12, iy_bot + 11, (0.2, 0.8, 0.2)) # [HUD & UI] Draw icon
    quad(cx + 5, iy_bot + 4, cx + 9, iy_bot + 8, (0.9, 0.9, 0.9)) # [HUD & UI] Draw icon
    draw_text(cx + 30, iy_bot, 1.3, f"HP:{lives}/5", (0.98, 0.98, 0.98)) # [HUD & UI] Draw text

    # Right gear/speed box (contained and compact). # [HUD & UI] Comment
    spx0, spx1 = x1 - 252, x1 - 96 # [HUD & UI] Set coords
    spy0, spy1 = y0 + 6, y1 - 6 # [HUD & UI] Set coords
    quad(spx0, spy0, spx1, spy1, (0.9, 0.9, 0.94)) # [HUD & UI] Draw box
    quad(spx0 + 2, spy0 + 2, spx1 - 2, spy1 - 2, (0.02, 0.02, 0.04)) # [HUD & UI] Draw inner

    # Gear on left side of speed box. # [HUD & UI] Comment
    draw_text(spx0 + 10, spy0 + 15, 2.0, "G", (0.88, 0.88, 0.92)) # [HUD & UI] Draw text
    draw_number(spx0 + 25, spy0 + 3, 4.0, gear, 1, (0.98, 0.98, 0.98)) # [HUD & UI] Draw number

    # Speed readout centered in box. # [HUD & UI] Comment
    draw_number(spx0 + 60, spy0 + 3, 4.0, speed_mph, 3, (0.98, 0.98, 0.98)) # [HUD & UI] Draw number
    draw_text(spx0 + 135, spy0 + 10, 1.2, "MPH", (0.98, 0.98, 0.98)) # [HUD & UI] Draw text

    # Right-side bar stack. # [HUD & UI] Comment
    mx0, mx1 = x1 - 88, x1 - 18 # [HUD & UI] Set coords
    my0, my1 = y0 + 7, y1 - 7 # [HUD & UI] Set coords
    quad(mx0, my0, mx1, my1, (0.1, 0.1, 0.12)) # [HUD & UI] Draw bg
    bar_n = 12 # [HUD & UI] Set count
    fill = int(clamp(player["speed"] / max(1.0, BOOST_SPEED_CAP), 0.0, 1.0) * bar_n + 0.5) # [HUD & UI] Calc fill
    bw = (mx1 - mx0 - 8) / float(bar_n) # [HUD & UI] Calc width
    for i in range(bar_n): # [HUD & UI] Loop bars
        bx0 = mx0 + 4 + i * bw # [HUD & UI] Calc X0
        bx1 = bx0 + bw - 1.0 # [HUD & UI] Calc X1
        if i < fill: # [HUD & UI] Check fill
            if i < 7: # [HUD & UI] Check segment
                col = (0.97, 0.97, 0.97) # [HUD & UI] Set color
            elif i < 10: # [HUD & UI] Check segment
                col = (0.98, 0.82, 0.2) # [HUD & UI] Set color
            elif i == 10: # [HUD & UI] Check segment
                col = (0.95, 0.36, 0.75) # [HUD & UI] Set color
            else: # [HUD & UI] Else
                col = (0.95, 0.18, 0.18) # [HUD & UI] Set color
        else: # [HUD & UI] Else empty
            col = (0.22, 0.22, 0.26) # [HUD & UI] Set color
        quad(bx0, my0 + 3, bx1, my1 - 3, col) # [HUD & UI] Draw bar

    # Mechanical-style speedometer (Required for Animated HUD feature) # [HUD & UI] Comment
    draw_speedometer(x1 - 300, y0 + 23, 20) # [HUD & UI] Draw speedometer

def draw_speedometer(cx, cy, radius): # [HUD & UI] Define draw_speedometer
    """Draw mechanical-style speedometer with animated needle.""" # [HUD & UI] Docstring
    # Background # [HUD & UI] Comment
    bg_col = (0.08, 0.08, 0.12) # [HUD & UI] Set color
    border_col = (0.25, 0.25, 0.3) # [HUD & UI] Set color

    # Circular background # [HUD & UI] Comment
    for i in range(20): # [HUD & UI] Loop segments
        a = (i / 20) * 2.0 * math.pi # [HUD & UI] Calc angle
        x1 = cx + math.cos(a) * radius # [HUD & UI] Calc X1
        y1 = cy + math.sin(a) * radius # [HUD & UI] Calc Y1
        x2 = cx + math.cos(a) * (radius - 3) # [HUD & UI] Calc X2
        y2 = cy + math.sin(a) * (radius - 3) # [HUD & UI] Calc Y2
        glBegin(GL_LINES) # [HUD & UI] Begin lines
        glColor3f(border_col[0], border_col[1], border_col[2]) # [HUD & UI] Set color
        glVertex2f(x1, y1) # [HUD & UI] Vertex 1
        glVertex2f(x2, y2) # [HUD & UI] Vertex 2
        glEnd() # [HUD & UI] End lines

    # Inner circle (drawn as octagon for efficiency) # [HUD & UI] Comment
    draw_circle_outline(cx, cy, radius - 5, bg_col) # [HUD & UI] Draw circle

    # Speed tick marks # [HUD & UI] Comment
    speed_disp = int(player["speed"] * 3.0) # [HUD & UI] Calc speed
    max_display = 200 # [HUD & UI] Set max

    for tick in range(12): # [HUD & UI] Loop ticks
        ta = -2.356 + tick * (2.356 * 2 / 11.0)  # -135 to +135 degrees # [HUD & UI] Calc angle
        tx1 = cx + math.cos(ta) * (radius - 8) # [HUD & UI] Calc X1
        ty1 = cy + math.sin(ta) * (radius - 8) # [HUD & UI] Calc Y1
        tx2 = cx + math.cos(ta) * (radius - 2) # [HUD & UI] Calc X2
        ty2 = cy + math.sin(ta) * (radius - 2) # [HUD & UI] Calc Y2
        col = (0.9, 0.2, 0.2) if tick >= 10 else (0.5, 0.5, 0.55) # [HUD & UI] Set color
        line(tx1, ty1, tx2, ty2, col) # [HUD & UI] Draw line

    # Needle # [HUD & UI] Comment
    needle_angle = -2.356 + min(1.0, speed_disp / float(max_display)) * (2.356 * 2) # [HUD & UI] Calc angle
    nx = cx + math.cos(needle_angle) * (radius - 10) # [HUD & UI] Calc NX
    ny = cy + math.sin(needle_angle) * (radius - 10) # [HUD & UI] Calc NY
    glLineWidth(2.5) # [HUD & UI] Set width
    line(cx, cy, nx, ny, (1.0, 0.2, 0.2)) # [HUD & UI] Draw needle
    glLineWidth(1.0) # [HUD & UI] Reset width

    # Center cap # [HUD & UI] Comment
    quad(cx - 5, cy - 5, cx + 5, cy + 5, (0.85, 0.85, 0.85)) # [HUD & UI] Draw cap

def draw_minimap(): # [HUD & UI] Define draw_minimap
    """ # [HUD & UI] Draw 2D orthographic mini-map overlay.
    POSITION NUMBERS visible on player and opponent icons. # [HUD & UI] Comment
    """ # [HUD & UI] Docstring end
    if not minimap_points: # [HUD & UI] Check points
        return # [HUD & UI] Return

    mx, my, mw, mh = 758, 190, 248, 182 # [HUD & UI] Set coords

    # Background # [HUD & UI] Comment
    quad(mx, my, mx + mw, my + mh, (0.04, 0.04, 0.07)) # [HUD & UI] Draw bg
    quad(mx + 2, my + 2, mx + mw - 2, my + mh - 2, (0.09, 0.09, 0.13)) # [HUD & UI] Draw frame

    # Track outline # [HUD & UI] Comment
    pts = minimap_points # [HUD & UI] Get points
    min_x = min(p[0] for p in pts) # [HUD & UI] Calc min X
    max_x = max(p[0] for p in pts) # [HUD & UI] Calc max X
    min_z = min(p[1] for p in pts) # [HUD & UI] Calc min Z
    max_z = max(p[1] for p in pts) # [HUD & UI] Calc max Z
    span_x = max(1e-5, max_x - min_x) # [HUD & UI] Calc span
    span_z = max(1e-5, max_z - min_z) # [HUD & UI] Calc span
    pad = 10 # [HUD & UI] Set pad
    draw_w = mw - pad * 2 # [HUD & UI] Calc width
    draw_h = mh - pad * 2 # [HUD & UI] Calc height

    glColor3f(0.4, 0.4, 0.45) # [HUD & UI] Set color
    glBegin(GL_LINES) # [HUD & UI] Begin lines
    step = max(1, len(pts) // 250) # [HUD & UI] Calc step
    for i in range(0, len(pts), step): # [HUD & UI] Loop points
        a = pts[i] # [HUD & UI] Get point A
        b = pts[(i + step) % len(pts)] # [HUD & UI] Get point B
        ax = mx + pad + ((a[0] - min_x) / span_x) * draw_w # [HUD & UI] Calc AX
        ay = my + pad + ((a[1] - min_z) / span_z) * draw_h # [HUD & UI] Calc AY
        bx = mx + pad + ((b[0] - min_x) / span_x) * draw_w # [HUD & UI] Calc BX
        by = my + pad + ((b[1] - min_z) / span_z) * draw_h # [HUD & UI] Calc BY
        glVertex2f(ax, ay) # [HUD & UI] Vertex A
        glVertex2f(bx, by) # [HUD & UI] Vertex B
    glEnd() # [HUD & UI] End lines

    # Player position (pink triangle) WITH POSITION NUMBER # [HUD & UI] Comment
    p_idx = int(player["z"] / SEGMENT_LENGTH) % len(pts) # [HUD & UI] Get index
    pp = pts[p_idx] # [HUD & UI] Get point
    ppx = mx + pad + ((pp[0] - min_x) / span_x) * draw_w # [HUD & UI] Calc X
    ppy = my + pad + ((pp[1] - min_z) / span_z) * draw_h # [HUD & UI] Calc Y

    # Draw player triangle # [HUD & UI] Comment
    glBegin(GL_LINES) # [HUD & UI] Begin lines
    glColor3f(0.95, 0.2, 0.58) # [HUD & UI] Set color
    glVertex2f(ppx, ppy - 5) # [HUD & UI] Vertex 1
    glVertex2f(ppx - 4, ppy + 4) # [HUD & UI] Vertex 2
    glVertex2f(ppx, ppy - 5) # [HUD & UI] Vertex 3
    glVertex2f(ppx + 4, ppy + 4) # [HUD & UI] Vertex 4
    glVertex2f(ppx - 4, ppy + 4) # [HUD & UI] Vertex 5
    glVertex2f(ppx + 4, ppy + 4) # [HUD & UI] Vertex 6
    glEnd() # [HUD & UI] End lines
    # POSITION NUMBER next to player icon # [HUD & UI] Comment
    draw_text(ppx + 8, ppy - 4, 1.3, str(player_position()), (0.95, 0.9, 0.98)) # [HUD & UI] Draw text

    # AI positions (green squares) WITH POSITION NUMBERS # [HUD & UI] Comment
    for ai in opponents: # [HUD & UI] Loop AI
        ai_idx = int(ai["z"] / SEGMENT_LENGTH) % len(pts) # [HUD & UI] Get index
        ap = pts[ai_idx] # [HUD & UI] Get point
        apx = mx + pad + ((ap[0] - min_x) / span_x) * draw_w # [HUD & UI] Calc X
        apy = my + pad + ((ap[1] - min_z) / span_z) * draw_h # [HUD & UI] Calc Y
        quad(apx - 2.5, apy - 2.5, apx + 2.5, apy + 2.5, (0.28, 0.88, 0.38)) # [HUD & UI] Draw square
        # POSITION NUMBER next to AI icon # [HUD & UI] Comment
        draw_text(apx + 6, apy - 3, 1.1, str(ai_position(ai)), (0.88, 0.95, 0.9)) # [HUD & UI] Draw text

def draw_countdown(): # [HUD & UI] Define draw_countdown
    """Draw race countdown overlay.""" # [HUD & UI] Docstring
    elapsed = 3.5 - countdown_timer # [HUD & UI] Calc elapsed
    if elapsed < 1.0: # [HUD & UI] Check time
        label = "3" # [HUD & UI] Set label
    elif elapsed < 2.0: # [HUD & UI] Check time
        label = "2" # [HUD & UI] Set label
    elif elapsed < 3.0: # [HUD & UI] Check time
        label = "1" # [HUD & UI] Set label
    else: # [HUD & UI] Else
        label = "GO!" # [HUD & UI] Set label

    # Background flash # [HUD & UI] Comment
    alpha = min(1.0, elapsed / 0.5) if elapsed < 0.5 else 1.0 # [HUD & UI] Calc alpha
    quad(WIDTH * 0.5 - 90, HEIGHT * 0.5 - 45, WIDTH * 0.5 + 90, HEIGHT * 0.5 + 45, # [HUD & UI] Draw bg
         (0.02, 0.02, 0.05)) # [HUD & UI] Color
    draw_text(WIDTH * 0.5 - len(label) * 14, HEIGHT * 0.5 - 12, 4.5, label, (0.98, 0.88, 0.12)) # [HUD & UI] Draw text

def draw_pause_overlay(): # [HUD & UI] Define draw_pause_overlay
    """Draw pause menu overlay.""" # [HUD & UI] Docstring
    quad(WIDTH * 0.5 - 150, HEIGHT * 0.5 - 110, WIDTH * 0.5 + 150, HEIGHT * 0.5 + 90, (0.03, 0.03, 0.06)) # [HUD & UI] Draw bg
    quad(WIDTH * 0.5 - 148, HEIGHT * 0.5 - 108, WIDTH * 0.5 + 148, HEIGHT * 0.5 + 88, (0.08, 0.08, 0.13)) # [HUD & UI] Draw frame

    draw_text(WIDTH * 0.5 - 45, HEIGHT * 0.5 + 60, 3.5, "PAUSED", (0.98, 0.88, 0.12)) # [HUD & UI] Draw text

    labels = ["RESUME (P)", "RESTART (R)", "MAIN MENU (M)"] # [HUD & UI] Set labels
    for i, lb in enumerate(labels): # [HUD & UI] Loop labels
        col = (0.98, 0.88, 0.12) if i == pause_option else (0.65, 0.7, 0.78) # [HUD & UI] Set color
        marker = "> " if i == pause_option else "  " # [HUD & UI] Set marker
        draw_text(WIDTH * 0.5 - 90, HEIGHT * 0.5 + 20 - i * 32, 2.5, marker + lb, col) # [HUD & UI] Draw text

def draw_finish_overlay(): # [HUD & UI] Define draw_finish_overlay
    """Draw race finish summary with leaderboard.""" # [HUD & UI] Docstring
    quad(150, 120, WIDTH - 150, HEIGHT - 120, (0.025, 0.025, 0.05)) # [HUD & UI] Draw bg
    quad(154, 124, WIDTH - 154, HEIGHT - 124, (0.09, 0.09, 0.14)) # [HUD & UI] Draw frame

    draw_text(WIDTH * 0.5 - 60, HEIGHT - 165, 4.0, "FINISH!", (0.98, 0.88, 0.12)) # [HUD & UI] Draw text

    pos = player_position() # [HUD & UI] Get position
    total_race_time = sum(race["lap_times"]) if race["lap_times"] else 0.0 # [HUD & UI] Calc time
    best_race = best_times.get(level_name) # [HUD & UI] Get best
    best_lap = best_lap_times.get(level_name) # [HUD & UI] Get best lap

    # Left column - Race stats # [HUD & UI] Comment
    draw_text(180, HEIGHT - 210, 2.5, f"POSITION: {pos}/{ai_count + 1}", (0.88, 0.92, 0.98)) # [HUD & UI] Draw text
    draw_text(180, HEIGHT - 240, 2.5, f"TOKENS: {score['tokens']}", (0.95, 0.82, 0.15)) # [HUD & UI] Draw text
    draw_text(180, HEIGHT - 265, 2.0, f"BANK TOTAL: {total_tokens_bank}", (0.82, 0.84, 0.48)) # [HUD & UI] Draw text
    draw_text(180, HEIGHT - 290, 2.5, f"HITS: {score['hits']}", (0.92, 0.26, 0.26)) # [HUD & UI] Draw text
    draw_text(180, HEIGHT - 320, 2.5, f"OVERTAKES: {score['overtakes']}", (0.28, 0.92, 0.42)) # [HUD & UI] Draw text
    draw_text(180, HEIGHT - 350, 2.2, "RACE TIME:", (0.65, 0.7, 0.78)) # [HUD & UI] Draw text
    draw_time_mmss_cc(300, HEIGHT - 350, 2.2, total_race_time, (0.82, 0.86, 0.92)) # [HUD & UI] Draw time

    # Lap times # [HUD & UI] Comment
    draw_text(180, HEIGHT - 385, 2.2, "LAP TIMES:", (0.65, 0.7, 0.78)) # [HUD & UI] Draw text
    for i, lt in enumerate(race["lap_times"][:NUM_LAPS]): # [HUD & UI] Loop laps
        draw_time_mmss_cc(180, HEIGHT - 415 - i * 25, 2.0, lt, (0.82, 0.86, 0.92)) # [HUD & UI] Draw time

    # Right column - Leaderboard # [HUD & UI] Comment
    draw_text(WIDTH - 380, HEIGHT - 210, 2.5, "LEADERBOARD", (0.98, 0.88, 0.12)) # [HUD & UI] Draw text
    if best_race is not None: # [HUD & UI] Check best
        draw_text(WIDTH - 380, HEIGHT - 245, 2.0, "BEST RACE", (0.65, 0.7, 0.78)) # [HUD & UI] Draw text
        draw_text(WIDTH - 380, HEIGHT - 268, 2.0, frames_to_time_str(best_race), (0.88, 0.92, 0.98)) # [HUD & UI] Draw time
    if best_lap is not None: # [HUD & UI] Check best lap
        draw_text(WIDTH - 380, HEIGHT - 300, 2.0, "BEST LAP", (0.65, 0.7, 0.78)) # [HUD & UI] Draw text
        draw_text(WIDTH - 380, HEIGHT - 323, 2.0, frames_to_time_str(best_lap), (0.88, 0.92, 0.98)) # [HUD & UI] Draw time

    draw_text(WIDTH - 380, HEIGHT - 360, 2.0, "TRACK", (0.65, 0.7, 0.78)) # [HUD & UI] Draw text
    draw_text(WIDTH - 380, HEIGHT - 383, 2.0, level_name, (0.88, 0.92, 0.98)) # [HUD & UI] Draw text

    # Options # [HUD & UI] Comment
    labels = ["RESTART (R)", "NEXT LEVEL", "MAIN MENU (M)"] # [HUD & UI] Set labels
    for i, lb in enumerate(labels): # [HUD & UI] Loop labels
        col = (0.98, 0.88, 0.12) if i == finish_option else (0.65, 0.7, 0.78) # [HUD & UI] Set color
        marker = "> " if i == finish_option else "  " # [HUD & UI] Set marker
        draw_text(180, HEIGHT - 480 - i * 28, 2.5, marker + lb, col) # [HUD & UI] Draw text

def draw_crash_overlay(): # [HUD & UI] Define draw_crash_overlay
    """Draw forced-restart crash overlay.""" # [HUD & UI] Docstring
    quad(0, 0, WIDTH, HEIGHT, (0.08, 0.0, 0.0)) # [HUD & UI] Draw bg
    draw_text(WIDTH * 0.5 - 120, HEIGHT * 0.58, 3.8, "CAR CRASHED", (0.98, 0.24, 0.24)) # [HUD & UI] Draw text
    
    lives = min(5, score["tokens"] // 30) # [HUD & UI] Calc lives
    if lives > 0: # [HUD & UI] Check lives
        draw_text(WIDTH * 0.5 - 300, HEIGHT * 0.48, 2.2, "PRESS L TO RESPAWN (1 LIFE) OR R TO RESTART", (0.24, 0.98, 0.24)) # [HUD & UI] Draw text
        draw_text(WIDTH * 0.5 - 90, HEIGHT * 0.40, 1.8, f"DAMAGE {int(score['damage'])}%", (0.95, 0.55, 0.55)) # [HUD & UI] Draw text
    else: # [HUD & UI] Else
        draw_text(WIDTH * 0.5 - 170, HEIGHT * 0.48, 2.2, "PRESS R OR ENTER TO RESTART", (0.95, 0.86, 0.24)) # [HUD & UI] Draw text
        draw_text(WIDTH * 0.5 - 90, HEIGHT * 0.40, 1.8, "OUT OF LIVES!", (0.95, 0.24, 0.24)) # [HUD & UI] Draw text

def draw_banner(): # [HUD & UI] Define draw_banner
    """Draw temporary banner message.""" # [HUD & UI] Docstring
    quad(WIDTH * 0.5 - 180, HEIGHT * 0.65 - 24, WIDTH * 0.5 + 180, HEIGHT * 0.65 + 24, (0.04, 0.04, 0.08)) # [HUD & UI] Draw bg
    draw_text(WIDTH * 0.5 - len(banner_text) * 7, HEIGHT * 0.65 - 10, 3.0, banner_text, (0.98, 0.88, 0.12)) # [HUD & UI] Draw text

def draw_menu(): # [HUD & UI] Define draw_menu
    """Draw main menu with options.""" # [HUD & UI] Docstring
    # Background # [HUD & UI] Comment
    quad(20, 20, WIDTH - 20, HEIGHT - 20, (0.1, 0.1, 0.16)) # [HUD & UI] Draw bg
    quad(24, 24, WIDTH - 24, HEIGHT - 24, (0.06, 0.06, 0.11)) # [HUD & UI] Draw frame

    # Title # [HUD & UI] Comment
    draw_text(WIDTH * 0.5 - 140, HEIGHT - 100, 5.5, "INITIAL D", (0.95, 0.2, 0.58)) # [HUD & UI] Draw title
    draw_text(WIDTH * 0.5 - 100, HEIGHT - 145, 3.0, "COMPLETE EDITION", (0.58, 0.63, 0.72)) # [HUD & UI] Draw subtitle

    # Instructions # [HUD & UI] Comment
    draw_text(50, HEIGHT - 185, 2.2, "ENTER: START RACE", (0.72, 0.78, 0.85)) # [HUD & UI] Draw text
    draw_text(50, HEIGHT - 212, 2.2, "UP/DOWN: SELECT   LEFT/RIGHT: ADJUST", (0.58, 0.63, 0.72)) # [HUD & UI] Draw text

    # Menu options # [HUD & UI] Comment
    items = [ # [HUD & UI] Items list start
        f"LEVEL: {level_name}", # [HUD & UI] Item
        f"AI COUNT: {ai_count}", # [HUD & UI] Item
        f"DIFFICULTY: {DIFFICULTY_PRESETS[difficulty_index][0]}", # [HUD & UI] Item
        f"THROTTLE: {keybinds['throttle'].upper()}", # [HUD & UI] Item
        f"BRAKE: {keybinds['brake'].upper()}", # [HUD & UI] Item
        f"STEER LEFT: {keybinds['left'].upper()}", # [HUD & UI] Item
        f"STEER RIGHT: {keybinds['right'].upper()}", # [HUD & UI] Item
        f"SOUND: {'ON' if sound_on else 'OFF'}", # [HUD & UI] Item
        f"MUSIC: {'ON' if music_on else 'OFF'}", # [HUD & UI] Item
    ] # [HUD & UI] Items list end

    for i, item in enumerate(items): # [HUD & UI] Loop items
        ypos = HEIGHT - 260 - i * 30 # [HUD & UI] Calc Y
        is_sel = (i == menu_option) # [HUD & UI] Check select
        col = (0.98, 0.88, 0.12) if is_sel else (0.62, 0.68, 0.75) # [HUD & UI] Set color
        prefix = "> " if is_sel else "  " # [HUD & UI] Set prefix
        draw_text(70, ypos, 2.5, prefix + item, col) # [HUD & UI] Draw text

    if waiting_for_bind is not None: # [HUD & UI] Check bind
        draw_text(70, 70, 2.8, f"PRESS KEY FOR {waiting_for_bind.upper()}...", (0.98, 0.38, 0.38)) # [HUD & UI] Draw text

    # Level list # [HUD & UI] Comment
    draw_text(WIDTH * 0.55, HEIGHT - 260, 2.2, "LEVELS:", (0.65, 0.7, 0.78)) # [HUD & UI] Draw text
    for i, preset in enumerate(LEVEL_PRESETS): # [HUD & UI] Loop presets
        locked = i >= unlocked_levels # [HUD & UI] Check locked
        label = f"{i + 1}. {preset[0]}" # [HUD & UI] Set label
        if locked: # [HUD & UI] Check locked
            col = (0.28, 0.28, 0.32) # [HUD & UI] Set color
            label += " (LOCKED)" # [HUD & UI] Add text
        elif i == level_index: # [HUD & UI] Check current
            col = (0.98, 0.88, 0.12) # [HUD & UI] Set color
        else: # [HUD & UI] Else
            col = (0.52, 0.58, 0.65) # [HUD & UI] Set color
        draw_text(WIDTH * 0.55, HEIGHT - 288 - i * 24, 2.0, label, col) # [HUD & UI] Draw text

    # Best times # [HUD & UI] Comment
    draw_text(WIDTH * 0.55, 150, 2.2, "BEST TIMES:", (0.65, 0.7, 0.78)) # [HUD & UI] Draw text
    entries = sorted(best_times.items(), key=lambda kv: kv[1])[:5] # [HUD & UI] Sort times
    if not entries: # [HUD & UI] Check empty
        draw_text(WIDTH * 0.55, 125, 2.0, "NO RECORDS YET", (0.38, 0.4, 0.45)) # [HUD & UI] Draw text
    else: # [HUD & UI] Else
        for i, (name, frames) in enumerate(entries): # [HUD & UI] Loop entries
            draw_text(WIDTH * 0.55, 125 - i * 22, 2.0, f"{name[:6]}: {frames_to_time_str(frames)}", (0.58, 0.63, 0.72)) # [HUD & UI] Draw text

    # Token bank # [HUD & UI] Comment
    draw_text(50, 35, 2.2, f"TOKEN BANK: {total_tokens_bank}   |   UNLOCKED: {unlocked_levels}/{len(LEVEL_PRESETS)}", (0.48, 0.53, 0.62)) # [HUD & UI] Draw text

    # Controls hint # [HUD & UI] Comment
    draw_text(WIDTH * 0.55, 60, 1.8, "CONTROLS: W/S or UP/DOWN - Accelerate/Brake | A/D or LEFT/RIGHT - Steer | C - Camera | P - Pause | ESC - Quit", (0.45, 0.5, 0.58)) # [HUD & UI] Draw text

# ============================================================================= # [SECTION] Separator
# GAME LOGIC (ANIMATE FUNCTION) # [SECTION] Game Logic section start
# ============================================================================= # [SECTION] Separator

def animate(): # [PHYSICS ENGINE] Define animate
    """Main game loop update function.""" # [PHYSICS ENGINE] Docstring
    global last_time, world_time, quit_requested # [PHYSICS ENGINE] Globals
    global game_state, countdown_timer, banner_timer # [PHYSICS ENGINE] Globals
    global race_frame, last_lap_frame_mark, current_lap_trace # [PHYSICS ENGINE] Globals
    global drift_combo, boost_active_timer, boost_flash_timer # [PHYSICS ENGINE] Globals
    global respawn_prompt_timer, respawn_invuln_timer # [PHYSICS ENGINE] Globals

    if quit_requested: # [PHYSICS ENGINE] Check quit
        for k in controls: # [PHYSICS ENGINE] Loop controls
            controls[k] = False # [PHYSICS ENGINE] Reset control
        player["speed"] = 0.0 # [PHYSICS ENGINE] Stop player
        glutPostRedisplay() # [PHYSICS ENGINE] Redisplay
        return # [PHYSICS ENGINE] Return

    now = time.perf_counter() # [PHYSICS ENGINE] Get time
    dt = now - last_time # [PHYSICS ENGINE] Calc dt
    last_time = now # [PHYSICS ENGINE] Set last time
    if dt > DT_MAX: # [PHYSICS ENGINE] Check dt
        dt = DT_MAX # [PHYSICS ENGINE] Clamp dt

    world_time += dt * FPS_TARGET # [PHYSICS ENGINE] Update world time
    update_atmosphere(dt) # [PHYSICS ENGINE] Update atmosphere

    if banner_timer > 0: # [PHYSICS ENGINE] Check banner
        banner_timer -= dt # [PHYSICS ENGINE] Dec timer
    if boost_active_timer > 0: # [PHYSICS ENGINE] Check boost
        boost_active_timer = max(0.0, boost_active_timer - dt) # [PHYSICS ENGINE] Dec timer
    if boost_flash_timer > 0: # [PHYSICS ENGINE] Check flash
        boost_flash_timer = max(0.0, boost_flash_timer - dt) # [PHYSICS ENGINE] Dec timer
    if respawn_prompt_timer > 0: # [PHYSICS ENGINE] Check prompt
        respawn_prompt_timer = max(0.0, respawn_prompt_timer - dt) # [PHYSICS ENGINE] Dec timer
    if respawn_invuln_timer > 0: # [PHYSICS ENGINE] Check invuln
        respawn_invuln_timer = max(0.0, respawn_invuln_timer - dt) # [PHYSICS ENGINE] Dec timer

    # Decay drift combo only when not actively cornering. # [PHYSICS ENGINE] Comment
    if game_state == "race": # [PHYSICS ENGINE] Check state
        is_cornering = (controls["left"] or controls["right"]) and player["speed"] > 28.0 # [PHYSICS ENGINE] Check corner
        if not is_cornering: # [PHYSICS ENGINE] Check not corner
            drift_combo = max(0, drift_combo - 1) # [PHYSICS ENGINE] Dec combo

    if game_state == "menu": # [PHYSICS ENGINE] Check menu
        glutPostRedisplay() # [PHYSICS ENGINE] Redisplay
        return # [PHYSICS ENGINE] Return

    if game_state == "countdown": # [PHYSICS ENGINE] Check countdown
        countdown_timer -= dt # [PHYSICS ENGINE] Dec timer
        if countdown_timer <= 0: # [PHYSICS ENGINE] Check done
            game_state = "race" # [PHYSICS ENGINE] Set state
            race["lap_start"] = time.perf_counter() # [PHYSICS ENGINE] Set start
            race["start_time"] = race["lap_start"] # [PHYSICS ENGINE] Set start
        glutPostRedisplay() # [PHYSICS ENGINE] Redisplay
        return # [PHYSICS ENGINE] Return

    if game_state == "pause": # [PHYSICS ENGINE] Check pause
        glutPostRedisplay() # [PHYSICS ENGINE] Redisplay
        return # [PHYSICS ENGINE] Return

    if game_state == "finish" or race["done"]: # [PHYSICS ENGINE] Check finish
        glutPostRedisplay() # [PHYSICS ENGINE] Redisplay
        return # [PHYSICS ENGINE] Return

    if game_state == "crash": # [PHYSICS ENGINE] Check crash
        glutPostRedisplay() # [PHYSICS ENGINE] Redisplay
        return # [PHYSICS ENGINE] Return

    # --- Active race state --- # [PHYSICS ENGINE] Comment
    now = time.perf_counter() # [PHYSICS ENGINE] Get time
    for name in controls: # [PHYSICS ENGINE] Loop controls
        if controls[name] and now > control_until[name]: # [PHYSICS ENGINE] Check timeout
            controls[name] = False # [PHYSICS ENGINE] Reset control

    race_frame += 1 # [PHYSICS ENGINE] Inc frame
    if race_frame % 2 == 0: # [PHYSICS ENGINE] Check even
        current_lap_trace.append((float(player["z"]), float(player["x"]))) # [PHYSICS ENGINE] Append trace

    prev_z = player["z"] # [PHYSICS ENGINE] Save Z
    update_player_physics(dt) # [PHYSICS ENGINE] Update physics
    update_camera() # [PHYSICS ENGINE] Update camera
    update_ai(dt) # [PHYSICS ENGINE] Update AI
    check_token_collisions() # [PHYSICS ENGINE] Check tokens
    check_prop_collisions() # [PHYSICS ENGINE] Check props
    check_ai_collisions() # [PHYSICS ENGINE] Check AI
    update_particles(dt) # [PHYSICS ENGINE] Update particles
    check_lap_completion(now, prev_z) # [PHYSICS ENGINE] Check lap

    glutPostRedisplay() # [PHYSICS ENGINE] Redisplay

def update_player_physics(dt): # [PHYSICS ENGINE] Define update_player_physics
    """ # [PHYSICS ENGINE] Movement & Drift Physics.
    Lateral movement tracked via player['x'] offset. # [PHYSICS ENGINE] Comment
    Centrifugal force pushes car outward on curves. # [PHYSICS ENGINE] Comment
    Drift mechanics add sliding when turning at speed. # [PHYSICS ENGINE] Comment
    """ # [PHYSICS ENGINE] Docstring end
    global player_heading, throttle_ramp, last_player_x, drift_combo # [PHYSICS ENGINE] Globals

    # Gear-based acceleration curve (slower at higher gears) # [PHYSICS ENGINE] Comment
    speed_mph = player["speed"] * 3.0 # [PHYSICS ENGINE] Calc speed
    if speed_mph < 10.0: # [PHYSICS ENGINE] Check gear
        base_accel = 10.0 / 3.0  # 1s for 10 km/h # [PHYSICS ENGINE] Set accel
    elif speed_mph < 20.0: # [PHYSICS ENGINE] Check gear
        base_accel = 10.0 / 3.0  # 1s for 10 km/h # [PHYSICS ENGINE] Set accel
    elif speed_mph < 40.0: # [PHYSICS ENGINE] Check gear
        base_accel = 10.0 / 3.0  # 2s for 20 km/h # [PHYSICS ENGINE] Set accel
    elif speed_mph < 70.0: # [PHYSICS ENGINE] Check gear
        base_accel = 7.5 / 3.0   # 4s for 30 km/h # [PHYSICS ENGINE] Set accel
    elif speed_mph < 100.0: # [PHYSICS ENGINE] Check gear
        base_accel = 3.75 / 3.0  # 8s for 30 km/h # [PHYSICS ENGINE] Set accel
    elif speed_mph < 120.0: # [PHYSICS ENGINE] Check gear
        base_accel = 1.0 / 3.0   # 1s for 1 km/h # [PHYSICS ENGINE] Set accel
    elif speed_mph < 130.0: # [PHYSICS ENGINE] Check gear
        base_accel = 0.5 / 3.0   # 2s for 1 km/h # [PHYSICS ENGINE] Set accel
    elif speed_mph < 140.0: # [PHYSICS ENGINE] Check gear
        base_accel = 0.333 / 3.0 # 3s for 1 km/h # [PHYSICS ENGINE] Set accel
    else: # [PHYSICS ENGINE] Else
        base_accel = 0.25 / 3.0  # 4s for 1 km/h # [PHYSICS ENGINE] Set accel

    accel = base_accel # [PHYSICS ENGINE] Set accel
    brake = BRAKE_RATE # [PHYSICS ENGINE] Set brake
    friction = FRICTION_RATE # [PHYSICS ENGINE] Set friction
    steer = STEER_STRENGTH # [PHYSICS ENGINE] Set steer

    # Check for boost zone # [PHYSICS ENGINE] Comment
    in_boost = check_in_boost() # [PHYSICS ENGINE] Check boost
    if in_boost: # [PHYSICS ENGINE] If boost
        accel += 80.0 # [PHYSICS ENGINE] Add accel
    if boost_active_timer > 0.0: # [PHYSICS ENGINE] If active
        accel += BOOST_ACCEL_BONUS # [PHYSICS ENGINE] Add bonus

    # Acceleration / braking # [PHYSICS ENGINE] Comment
    if controls["up"]: # [PHYSICS ENGINE] Check up
        throttle_ramp = min(1.0, throttle_ramp + dt * 0.9) # [PHYSICS ENGINE] Ramp up
        # Apply exact raw acceleration to match requested timings # [PHYSICS ENGINE] Comment
        # Use game-time seconds (assuming 60 FPS) instead of real-time dt # [PHYSICS ENGINE] Comment
        player["speed"] += accel * (1.0 / 60.0) # [PHYSICS ENGINE] Add speed
    elif controls["down"]: # [PHYSICS ENGINE] Check down
        throttle_ramp = max(0.0, throttle_ramp - dt * 2.5) # [PHYSICS ENGINE] Ramp down
        player["speed"] -= brake * (1.0 / 60.0) # [PHYSICS ENGINE] Sub speed
    else: # [PHYSICS ENGINE] Else
        throttle_ramp = max(0.0, throttle_ramp - dt * 1.6) # [PHYSICS ENGINE] Ramp down
        player["speed"] -= friction * (1.0 / 60.0) # [PHYSICS ENGINE] Sub friction

    seg_index = int(player["z"] / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [PHYSICS ENGINE] Get index
    seg = segments[seg_index] # [PHYSICS ENGINE] Get segment

    # Steering (speed-dependent) # [PHYSICS ENGINE] Comment
    # Cap speed_pct so handling remains stable even at massive boost speeds # [PHYSICS ENGINE] Comment
    speed_pct = clamp(player["speed"] / player["max_speed"], 0.0, 1.0) # [PHYSICS ENGINE] Calc pct
    turn_input = 0.0 # [PHYSICS ENGINE] Init input
    if controls["left"]: # [PHYSICS ENGINE] Check left
        turn_input -= 1.0 # [PHYSICS ENGINE] Set input
        player["x"] -= steer * dt * (0.5 + speed_pct) # [PHYSICS ENGINE] Move X
    if controls["right"]: # [PHYSICS ENGINE] Check right
        turn_input += 1.0 # [PHYSICS ENGINE] Set input
        player["x"] += steer * dt * (0.5 + speed_pct) # [PHYSICS ENGINE] Move X

    # Drift slip: at higher speed, steering introduces lateral slide. # [PHYSICS ENGINE] Comment
    if abs(turn_input) > 0.0 and speed_pct > 0.22: # [PHYSICS ENGINE] Check drift
        drift_strength = (speed_pct - 0.22) / 0.78 # [PHYSICS ENGINE] Calc strength
        drift_strength = clamp(drift_strength, 0.0, 1.0) # [PHYSICS ENGINE] Clamp strength
        slip = turn_input * DRIFT_FACTOR * (0.7 + abs(seg["curve"]) * 135.0) # [PHYSICS ENGINE] Calc slip
        if boost_active_timer > 0.0: # [PHYSICS ENGINE] Check boost
            slip *= 0.05  # Massive grip during boost # [PHYSICS ENGINE] Reduce slip
        player["x"] += slip * dt * drift_strength # [PHYSICS ENGINE] Apply slip
        player["speed"] -= 6.0 * drift_strength * dt # [PHYSICS ENGINE] Bleed speed
    elif speed_pct > 0.2: # [PHYSICS ENGINE] Else check speed
        # Mild recentering when not steering, to keep control stable. # [PHYSICS ENGINE] Comment
        player["x"] *= max(0.0, 1.0 - dt * 0.9) # [PHYSICS ENGINE] Recenter X

    # Centrifugal force on curves # [PHYSICS ENGINE] Comment
    centrifugal = seg["curve"] * player["speed"] * CENTRIFUGAL_FACTOR * (0.7 + speed_pct * 0.7) # [PHYSICS ENGINE] Calc force
    if boost_active_timer > 0.0: # [PHYSICS ENGINE] Check boost
        centrifugal *= 0.02  # Negate almost all centrifugal push-out during boost # [PHYSICS ENGINE] Reduce force
    player["x"] -= centrifugal * dt # [PHYSICS ENGINE] Apply force

    # Off-road penalty # [PHYSICS ENGINE] Comment
    if abs(player["x"]) > 1.0: # [PHYSICS ENGINE] Check offroad
        player["speed"] -= OFFROAD_FRICTION * dt # [PHYSICS ENGINE] Apply friction

    # Clamp values # [PHYSICS ENGINE] Comment
    speed_cap = BOOST_SPEED_CAP if boost_active_timer > 0.0 else player["max_speed"] # [PHYSICS ENGINE] Set cap
    if boost_active_timer > 0.0: # [PHYSICS ENGINE] Check boost
        player["speed"] += BOOST_ACCEL_BONUS * 0.45 * dt # [PHYSICS ENGINE] Add boost speed
    player["speed"] = clamp(player["speed"], 0.0, speed_cap) # [PHYSICS ENGINE] Clamp speed
    player["x"] = clamp(player["x"], -1.8, 1.8) # [PHYSICS ENGINE] Clamp X

    # Drift detection and particle spawning # [PHYSICS ENGINE] Comment
    lateral_delta = player["x"] - last_player_x # [PHYSICS ENGINE] Calc delta
    spawn_drift_particles(lateral_delta) # [PHYSICS ENGINE] Spawn particles

    # Keep heading value in sync with visible lateral movement. # [PHYSICS ENGINE] Comment
    steer_influence = 0.0 # [PHYSICS ENGINE] Init influence
    if controls["left"]: # [PHYSICS ENGINE] Check left
        steer_influence -= 0.35 # [PHYSICS ENGINE] Set influence
    if controls["right"]: # [PHYSICS ENGINE] Check right
        steer_influence += 0.35 # [PHYSICS ENGINE] Set influence
    target_heading = clamp((lateral_delta * 7.5) + steer_influence, -1.0, 1.0) # [PHYSICS ENGINE] Calc target
    player_heading += (target_heading - player_heading) * min(1.0, dt * 10.0) # [PHYSICS ENGINE] Lerp heading
    last_player_x = player["x"] # [PHYSICS ENGINE] Save X

    # Move forward # [PHYSICS ENGINE] Comment
    player["z"] = wrap_z(player["z"] + player["speed"] * 60.0 * dt) # [PHYSICS ENGINE] Update Z

def check_in_boost(): # [BOOST SYSTEM] Define check_in_boost
    """Check if player is in a boost zone.""" # [BOOST SYSTEM] Docstring
    pz = player["z"] # [BOOST SYSTEM] Get Z
    for bz0, bz1 in boost_zones: # [BOOST SYSTEM] Loop zones
        # Handle wraparound # [BOOST SYSTEM] Comment
        if bz0 < bz1: # [BOOST SYSTEM] Check normal
            if bz0 <= pz <= bz1: # [BOOST SYSTEM] Check range
                return True # [BOOST SYSTEM] Return true
        else: # [BOOST SYSTEM] Else wrap
            if pz >= bz0 or pz <= bz1: # [BOOST SYSTEM] Check range
                return True # [BOOST SYSTEM] Return true
    return False # [BOOST SYSTEM] Return false

def update_camera(): # [PHYSICS ENGINE] Define update_camera
    """Update camera position based on mode.""" # [PHYSICS ENGINE] Docstring
    seg_index = int(player["z"] / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [PHYSICS ENGINE] Get index
    seg = segments[seg_index] # [PHYSICS ENGINE] Get segment
    camera["z"] = player["z"] # [PHYSICS ENGINE] Set Z
    speed_pct = clamp(player["speed"] / max(1.0, player["max_speed"]), 0.0, 1.0) # [PHYSICS ENGINE] Calc pct

    if camera_mode == "fpp": # [PHYSICS ENGINE] Check FPP
        # First-person: camera at driver eye level # [PHYSICS ENGINE] Comment
        # Keep camera rigidly locked to player's lateral position (No road bias) # [PHYSICS ENGINE] Comment
        target_x = player["x"] # [PHYSICS ENGINE] Set target
        camera["x"] += (target_x - camera["x"]) * (0.25 + speed_pct * 0.25) # [PHYSICS ENGINE] Lerp X
        camera["y"] = seg["y"] + 200.0 # [PHYSICS ENGINE] Set Y
        camera["depth"] = 0.95 # [PHYSICS ENGINE] Set depth
    else: # [PHYSICS ENGINE] Else TPP
        # Third-person: chase camera # [PHYSICS ENGINE] Comment
        # Keep camera strictly locked to player's lateral position for classic centered-sprite look # [PHYSICS ENGINE] Comment
        target_x = player["x"] # [PHYSICS ENGINE] Set target
        camera["x"] += (target_x - camera["x"]) * (0.25 + speed_pct * 0.25) # [PHYSICS ENGINE] Lerp X
        camera["y"] = CAMERA_HEIGHT + seg["y"] # [PHYSICS ENGINE] Set Y
        camera["depth"] = 0.84 # [PHYSICS ENGINE] Set depth

def update_ai(dt): # [AI ENGINE] Define update_ai
    """ # [AI ENGINE] Update AI opponent behavior.
    AI always tries to overtake player and blocks randomly. # [AI ENGINE] Comment
    AI speed is relative to player speed. # [AI ENGINE] Comment
    """ # [AI ENGINE] Docstring end
    for ai in opponents: # [AI ENGINE] Loop AI
        old_z = ai["z"] # [AI ENGINE] Save Z
        seg_idx = int(ai["z"] / SEGMENT_LENGTH) % TOTAL_SEGMENTS # [AI ENGINE] Get index
        seg = segments[seg_idx] # [AI ENGINE] Get segment
        ai["block_timer"] = max(0.0, ai["block_timer"] - dt) # [AI ENGINE] Dec timer
        ai["block_cooldown"] = max(0.0, ai["block_cooldown"] - dt) # [AI ENGINE] Dec cooldown

        player_progress = entity_progress_player() # [AI ENGINE] Get player progress
        ai_progress = entity_progress_ai(ai) # [AI ENGINE] Get AI progress
        gap = player_progress - ai_progress # [AI ENGINE] Calc gap
        ai_dz = (ai["z"] - player["z"] + TRACK_LENGTH) % TRACK_LENGTH # [AI ENGINE] Calc dz
        player_speed = max(20.0, player["speed"]) # [AI ENGINE] Get player speed

        diff_mul = DIFFICULTY_PRESETS[difficulty_index][1] # [AI ENGINE] Get diff mul
        
        # Difficulty modifiers # [AI ENGINE] Comment
        base_aggression = ai["aggression"] * diff_mul # [AI ENGINE] Calc aggression
        block_chance = 0.0 # [AI ENGINE] Init chance
        if difficulty_index == 1: block_chance = 0.01 # [AI ENGINE] Set chance
        elif difficulty_index >= 2: block_chance = 0.03 # [AI ENGINE] Set chance
        
        # AI speed relative to player - always trying to catch up or beat player # [AI ENGINE] Comment
        if gap > 0: # [AI ENGINE] Check behind
            # AI behind player - try to catch up # [AI ENGINE] Comment
            desired_speed = player_speed * (1.0 + 0.01 * diff_mul + base_aggression * 0.04) + clamp(gap / TRACK_LENGTH, 0.0, 0.25) * 20.0 # [AI ENGINE] Calc speed
        else: # [AI ENGINE] Else ahead
            # AI ahead of player - try to maintain lead # [AI ENGINE] Comment
            desired_speed = player_speed * (0.98 + base_aggression * 0.03) + clamp(-gap / TRACK_LENGTH, 0.0, 0.2) * 10.0 # [AI ENGINE] Calc speed

        desired_speed += math.sin(world_time * 0.03 + ai["lane_bias"]) * 1.25 * diff_mul # [AI ENGINE] Add weave
        ai["speed"] += (desired_speed - ai["speed"]) * min(1.0, dt * 3.0) # [AI ENGINE] Lerp speed

        # Move forward # [AI ENGINE] Comment
        ai["z"] = wrap_z(ai["z"] + ai["speed"] * 50.0 * dt) # [AI ENGINE] Update Z

        # Weave slightly # [AI ENGINE] Comment
        ai["x"] += math.sin(ai["z"] * 0.0008 + ai["lane_bias"]) * dt * 0.12 * diff_mul # [AI ENGINE] Add weave
        ai["x"] += (ai["target_x"] - ai["x"]) * 0.04 # [AI ENGINE] Lerp X

        # Centrifugal force # [AI ENGINE] Comment
        ai["x"] -= seg["curve"] * 0.018 # [AI ENGINE] Apply force
        ai["x"] = clamp(ai["x"], -0.95, 0.95) # [AI ENGINE] Clamp X

        # AGGRESSIVE BLOCKING - AI blocks player randomly when being overtaken # [AI ENGINE] Comment
        if boost_active_timer > 0.0: # [AI ENGINE] Check boost
            ai["block_timer"] = 0.0  # Abort block if player is boosting # [AI ENGINE] Reset timer

        if block_chance > 0.0 and gap < 0 and ai_dz < SEGMENT_LENGTH * 6.0 and player["speed"] > ai["speed"] - 2.5 and boost_active_timer <= 0.0: # [AI ENGINE] Check block
            if ai["block_timer"] <= 0.0 and ai["block_cooldown"] <= 0.0 and random.random() < block_chance: # [AI ENGINE] Check chance
                ai["block_timer"] = random.uniform(1.0, 2.0) # [AI ENGINE] Set timer
                ai["block_cooldown"] = random.uniform(5.0, 10.0) # [AI ENGINE] Set cooldown
                # Move into player's lane to block # [AI ENGINE] Comment
                ai["target_x"] = clamp(player["x"] + random.uniform(-0.35, 0.35), -0.9, 0.9) # [AI ENGINE] Set target
        elif gap > 0: # [AI ENGINE] Else behind
            # AI behind player tries to choose passing lanes # [AI ENGINE] Comment
            if abs(ai["x"] - player["x"]) < 0.18: # [AI ENGINE] Check close
                ai["target_x"] = clamp(player["x"] + (-0.35 if ai["x"] >= player["x"] else 0.35), -0.9, 0.9) # [AI ENGINE] Set target
            elif ai["block_timer"] <= 0.0: # [AI ENGINE] Check timer
                ai["target_x"] = clamp(ai["lane_bias"], -0.85, 0.85) # [AI ENGINE] Set target

        if ai["block_timer"] > 0.0: # [AI ENGINE] Check block
            # Actively block during block timer # [AI ENGINE] Comment
            ai["target_x"] = clamp(player["x"] + math.sin(world_time * 0.05 + ai["aggression"]) * 0.1, -0.9, 0.9) # [AI ENGINE] Set target

        diff_mul = DIFFICULTY_PRESETS[difficulty_index][1] # [AI ENGINE] Get diff mul
        ai["speed"] = clamp(ai["speed"], 25.0 * diff_mul, 50.0 * diff_mul) # [AI ENGINE] Clamp speed

        # Lap counting # [AI ENGINE] Comment
        if old_z > ai["z"]: # [AI ENGINE] Check wrap
            ai["lap"] += 1 # [AI ENGINE] Inc lap

        # Overtake detection # [AI ENGINE] Comment
        if old_z > player["z"] and ai["z"] < player["z"]: # [AI ENGINE] Check overtake
            score["overtakes"] += 1 # [AI ENGINE] Inc overtakes

def check_token_collisions(): # [COLLISION DAMAGE] Define check_token_collisions
    """Check player collision with tokens.""" # [COLLISION DAMAGE] Docstring
    for t in tokens: # [COLLISION DAMAGE] Loop tokens
        if t["taken"]: # [COLLISION DAMAGE] Check taken
            continue # [COLLISION DAMAGE] Skip
        dz = (t["z"] - player["z"] + TRACK_LENGTH) % TRACK_LENGTH # [COLLISION DAMAGE] Calc dz
        if dz < SEGMENT_LENGTH * COLLISION_TOKEN_DZ and abs(t["x"] - player["x"]) < COLLISION_TOKEN_DX: # [COLLISION DAMAGE] Check hit
            t["taken"] = True # [COLLISION DAMAGE] Set taken
            score["tokens"] += 1 # [COLLISION DAMAGE] Inc tokens

def check_prop_collisions(): # [COLLISION DAMAGE] Define check_prop_collisions
    """Check player collision with props.""" # [COLLISION DAMAGE] Docstring
    if game_state == "crash": # [COLLISION DAMAGE] Check crash
        return # [COLLISION DAMAGE] Return
    for p in props: # [COLLISION DAMAGE] Loop props
        if not p.get("collidable", False): # [COLLISION DAMAGE] Check collidable
            continue # [COLLISION DAMAGE] Skip
        dz = (p["z"] - player["z"] + TRACK_LENGTH) % TRACK_LENGTH # [COLLISION DAMAGE] Calc dz
        if dz < SEGMENT_LENGTH * COLLISION_PROP_DZ and abs(p["x"] - player["x"]) < COLLISION_PROP_DX: # [COLLISION DAMAGE] Check hit
            apply_collision_damage("prop", player["speed"]) # [COLLISION DAMAGE] Apply damage
            break # [COLLISION DAMAGE] Break

def check_ai_collisions(): # [COLLISION DAMAGE] Define check_ai_collisions
    """Check player collision with AI - triggers respawn prompt.""" # [COLLISION DAMAGE] Docstring
    global respawn_prompt_timer, last_collision_source # [COLLISION DAMAGE] Globals

    if respawn_invuln_timer > 0.0 or game_state == "crash": # [COLLISION DAMAGE] Check invuln
        return # [COLLISION DAMAGE] Return

    for ai in opponents: # [COLLISION DAMAGE] Loop AI
        dz = (ai["z"] - player["z"] + TRACK_LENGTH) % TRACK_LENGTH # [COLLISION DAMAGE] Calc dz
        if dz < SEGMENT_LENGTH * COLLISION_AI_DZ and abs(ai["x"] - player["x"]) < COLLISION_AI_DX: # [COLLISION DAMAGE] Check hit
            apply_collision_damage("ai", player["speed"]) # [COLLISION DAMAGE] Apply damage
            
            # SPAWN FIERY CRASH PARTICLES # [COLLISION DAMAGE] Comment
            base_x = WIDTH * 0.5 + player["x"] * 140.0 # [COLLISION DAMAGE] Calc X
            base_y = 70.0 if camera_mode == "tpp" else 55.0 # [COLLISION DAMAGE] Calc Y
            for _ in range(15): # [COLLISION DAMAGE] Loop particles
                particles.append({ # [COLLISION DAMAGE] Append particle
                    "x": base_x + random.uniform(-40.0, 40.0), # [COLLISION DAMAGE] Set X
                    "y": base_y + random.uniform(-20.0, 20.0), # [COLLISION DAMAGE] Set Y
                    "vx": random.uniform(-60.0, 60.0), # [COLLISION DAMAGE] Set VX
                    "vy": random.uniform(10.0, 70.0), # [COLLISION DAMAGE] Set VY
                    "s": random.uniform(6.0, 18.0), # [COLLISION DAMAGE] Set size
                    "life": random.uniform(0.4, 0.9), # [COLLISION DAMAGE] Set life
                    "type": "fire" # [COLLISION DAMAGE] Set type
                }) # [COLLISION DAMAGE] End append

            if game_state != "crash": # [COLLISION DAMAGE] Check state
                respawn_prompt_timer = RESPAWN_PROMPT_DURATION # [COLLISION DAMAGE] Set timer
                last_collision_source = "ai" # [COLLISION DAMAGE] Set source
                show_banner("CONTACT! LEFT CLICK TO RESPAWN (50 PTS)") # [COLLISION DAMAGE] Show banner
            break # [COLLISION DAMAGE] Break

def update_particles(dt): # [PARTICLE SYSTEM] Define update_particles
    """Update particle physics.""" # [PARTICLE SYSTEM] Docstring
    for puff in particles: # [PARTICLE SYSTEM] Loop particles
        puff["x"] += puff["vx"] * dt # [PARTICLE SYSTEM] Update X
        puff["y"] += puff["vy"] * dt # [PARTICLE SYSTEM] Update Y
        puff["s"] *= 1.025 # [PARTICLE SYSTEM] Grow size
        puff["life"] -= dt * 0.75 # [PARTICLE SYSTEM] Dec life
    particles[:] = [p for p in particles if p["life"] > 0.0] # [PARTICLE SYSTEM] Filter dead

def check_lap_completion(now, prev_z): # [PHYSICS ENGINE] Define check_lap_completion
    """Detect lap completion.""" # [PHYSICS ENGINE] Docstring
    global banner_text, banner_timer, race_frame, last_lap_frame_mark, current_lap_trace, game_state # [PHYSICS ENGINE] Globals

    if not race["lap_armed"]: # [PHYSICS ENGINE] Check armed
        if player["z"] > TRACK_LENGTH * 0.2: # [PHYSICS ENGINE] Check progress
            race["lap_armed"] = True # [PHYSICS ENGINE] Arm lap
        return # [PHYSICS ENGINE] Return

    # Detect crossing start/finish line # [PHYSICS ENGINE] Comment
    if prev_z > TRACK_LENGTH * 0.9 and player["z"] < TRACK_LENGTH * 0.1: # [PHYSICS ENGINE] Check crossing
        lap_time = now - race["lap_start"] # [PHYSICS ENGINE] Calc time
        race["lap_times"].append(lap_time) # [PHYSICS ENGINE] Append time
        race["lap_start"] = now # [PHYSICS ENGINE] Set start
        race["laps"] += 1 # [PHYSICS ENGINE] Inc laps
        race["lap_armed"] = False # [PHYSICS ENGINE] Disarm

        lap_frames = race_frame - last_lap_frame_mark # [PHYSICS ENGINE] Calc frames
        last_lap_frame_mark = race_frame # [PHYSICS ENGINE] Set mark

        # Check for new lap record # [PHYSICS ENGINE] Comment
        prev_best = best_lap_times.get(level_name) # [PHYSICS ENGINE] Get best
        if prev_best is None or lap_frames < prev_best: # [PHYSICS ENGINE] Check record
            best_lap_times[level_name] = lap_frames # [PHYSICS ENGINE] Set best
            ghost_laps[level_name] = list(current_lap_trace) # [PHYSICS ENGINE] Save ghost
            show_banner("NEW LAP RECORD!") # [PHYSICS ENGINE] Show banner
        else: # [PHYSICS ENGINE] Else
            show_banner("LAP COMPLETE!") # [PHYSICS ENGINE] Show banner

        current_lap_trace = [] # [PHYSICS ENGINE] Reset trace

        # Check race completion # [PHYSICS ENGINE] Comment
        if race["laps"] >= race["max_laps"]: # [PHYSICS ENGINE] Check done
            race["done"] = True # [PHYSICS ENGINE] Set done
            game_state = "finish" # [PHYSICS ENGINE] Set state
            finalize_race() # [PHYSICS ENGINE] Finalize

def player_position(): # [PHYSICS ENGINE] Define player_position
    """Calculate player's current race position.""" # [PHYSICS ENGINE] Docstring
    player_progress = race["laps"] * TRACK_LENGTH + player["z"] # [PHYSICS ENGINE] Calc progress
    ahead = 1 # [PHYSICS ENGINE] Init rank
    for ai in opponents: # [PHYSICS ENGINE] Loop AI
        ai_progress = ai["lap"] * TRACK_LENGTH + ai["z"] # [PHYSICS ENGINE] Calc progress
        if ai_progress > player_progress: # [PHYSICS ENGINE] Check ahead
            ahead += 1 # [PHYSICS ENGINE] Inc rank
    return ahead # [PHYSICS ENGINE] Return rank

def ghost_position(): # [PHYSICS ENGINE] Define ghost_position
    """Get ghost car position from best lap.""" # [PHYSICS ENGINE] Docstring
    ghost = ghost_laps.get(level_name) # [PHYSICS ENGINE] Get ghost
    best_lap = best_lap_times.get(level_name) # [PHYSICS ENGINE] Get best
    if not ghost or not best_lap: # [PHYSICS ENGINE] Check valid
        return None # [PHYSICS ENGINE] Return None

    lap_frame = race_frame - last_lap_frame_mark # [PHYSICS ENGINE] Calc frame
    if lap_frame < 0: # [PHYSICS ENGINE] Check negative
        lap_frame = 0 # [PHYSICS ENGINE] Set zero
    if lap_frame >= best_lap: # [PHYSICS ENGINE] Check max
        lap_frame = best_lap - 1 # [PHYSICS ENGINE] Set max

    idx = lap_frame // 2 # [PHYSICS ENGINE] Calc index
    idx = clamp(idx, 0, len(ghost) - 1) # [PHYSICS ENGINE] Clamp index
    if idx < 0: # [PHYSICS ENGINE] Check negative
        return None # [PHYSICS ENGINE] Return None
    return ghost[idx] # [PHYSICS ENGINE] Return pos

def show_banner(text): # [HUD & UI] Define show_banner
    """Display temporary banner message.""" # [HUD & UI] Docstring
    global banner_text, banner_timer # [HUD & UI] Globals
    banner_text = text # [HUD & UI] Set text
    banner_timer = 2.5 # [HUD & UI] Set timer

def finalize_race(): # [PHYSICS ENGINE] Define finalize_race
    """Process race end results.""" # [PHYSICS ENGINE] Docstring
    global total_tokens_bank, unlocked_levels # [PHYSICS ENGINE] Globals

    # Add tokens to bank # [PHYSICS ENGINE] Comment
    total_tokens_bank += score["tokens"] # [PHYSICS ENGINE] Add tokens
    
    # Record race time # [PHYSICS ENGINE] Comment
    race_total = race_frame # [PHYSICS ENGINE] Get frames
    prev_best = best_times.get(level_name) # [PHYSICS ENGINE] Get best
    if prev_best is None or race_total < prev_best: # [PHYSICS ENGINE] Check record
        best_times[level_name] = race_total # [PHYSICS ENGINE] Set best

    # Unlock next level logic: Top 3 finish and <= RACE_TARGET_SECONDS # [PHYSICS ENGINE] Comment
    old_unlock = unlocked_levels # [PHYSICS ENGINE] Save old
    pos = player_position() # [PHYSICS ENGINE] Get pos
    time_limit_frames = RACE_TARGET_SECONDS * 60.0 # [PHYSICS ENGINE] Calc limit

    if pos <= 3 and race_total <= time_limit_frames: # [PHYSICS ENGINE] Check unlock
        if level_index + 2 > unlocked_levels: # [PHYSICS ENGINE] Check index
            unlocked_levels = min(len(LEVEL_PRESETS), level_index + 2) # [PHYSICS ENGINE] Set unlock

    if unlocked_levels > old_unlock: # [PHYSICS ENGINE] Check new unlock
        show_banner("LEVEL UNLOCKED!") # [PHYSICS ENGINE] Show banner
    else: # [PHYSICS ENGINE] Else
        if pos > 3 or race_total > time_limit_frames: # [PHYSICS ENGINE] Check fail
            show_banner("FINISH TOP 3 UNDER 1:30 TO UNLOCK!") # [PHYSICS ENGINE] Show banner

    save_profile() # [PHYSICS ENGINE] Save profile

# ============================================================================= # [SECTION] Separator
# RACE / MENU STATE MANAGEMENT # [SECTION] State Management section start
# ============================================================================= # [SECTION] Separator

def start_race(): # [STATE] Define start_race
    """Initialize and start a new race.""" # [STATE] Docstring
    global game_state, countdown_timer, race_frame, last_lap_frame_mark, current_lap_trace # [STATE] Globals
    global drift_combo, drift_score, max_drift_combo # [STATE] Globals
    global boost_active_timer, boost_flash_timer, respawn_prompt_timer, respawn_invuln_timer # [STATE] Globals

    game_state = "countdown" # [STATE] Set state
    countdown_timer = 3.5 # [STATE] Set timer
    race_frame = 0 # [STATE] Reset frame
    last_lap_frame_mark = 0 # [STATE] Reset mark
    current_lap_trace = [] # [STATE] Reset trace
    drift_combo = 0 # [STATE] Reset combo
    drift_score = 0 # [STATE] Reset score
    max_drift_combo = 0 # [STATE] Reset max
    boost_active_timer = 0.0 # [STATE] Reset timer
    boost_flash_timer = 0.0 # [STATE] Reset timer
    respawn_prompt_timer = 0.0 # [STATE] Reset timer
    respawn_invuln_timer = 0.0 # [STATE] Reset timer
    reset_race() # [STATE] Reset race

def reset_race(): # [STATE] Define reset_race
    """Reset race state to beginning.""" # [STATE] Docstring
    global minimap_points, player_heading, throttle_ramp, last_player_x, last_collision_source # [STATE] Globals

    player["speed"] = 0.0 # [STATE] Reset speed
    player["x"] = 0.0 # [STATE] Reset X
    player["z"] = 0.0 # [STATE] Reset Z
    player["lap"] = 0 # [STATE] Reset lap
    player_heading = 0.0 # [STATE] Reset heading
    throttle_ramp = 0.0 # [STATE] Reset ramp
    last_player_x = 0.0 # [STATE] Reset X

    score["tokens"] = 0 # [STATE] Reset tokens
    score["hits"] = 0 # [STATE] Reset hits
    score["overtakes"] = 0 # [STATE] Reset overtakes
    score["boost_used"] = 0 # [STATE] Reset boost
    score["respawns"] = 0 # [STATE] Reset respawns
    score["damage"] = 0.0 # [STATE] Reset damage

    race["laps"] = 0 # [STATE] Reset laps
    race["lap_start"] = time.perf_counter() # [STATE] Set start
    race["lap_times"] = [] # [STATE] Reset times
    race["done"] = False # [STATE] Reset done
    race["lap_armed"] = False # [STATE] Reset armed
    last_collision_source = "" # [STATE] Reset source

    particles.clear() # [STATE] Clear particles
    build_track() # [STATE] Build track
    minimap_points = build_minimap_points() # [STATE] Build minimap

def change_level(direction): # [STATE] Define change_level
    """Change to next/previous level.""" # [STATE] Docstring
    global level_index, level_name # [STATE] Globals
    max_idx = max(0, unlocked_levels - 1) # [STATE] Calc max
    level_index = (level_index + direction) % (max_idx + 1) # [STATE] Set index
    level_name = LEVEL_PRESETS[level_index][0] # [STATE] Set name
    save_profile() # [STATE] Save profile

# ============================================================================= # [SECTION] Separator
# INPUT HANDLING # [SECTION] Input Handling section start
# ============================================================================= # [SECTION] Separator

def hold_control(name, now, sticky=False): # [INPUT HANDLING] Define hold_control
    """Set control to held state.""" # [INPUT HANDLING] Docstring
    controls[name] = True # [INPUT HANDLING] Set control
    control_until[name] = math.inf if sticky else (now + HOLD_TIMEOUT) # [INPUT HANDLING] Set timeout

def keyboard(key, _x, _y): # [INPUT HANDLING] Define keyboard
    """Handle keyboard input.""" # [INPUT HANDLING] Docstring
    global quit_requested, camera_mode, game_state # [INPUT HANDLING] Globals
    global menu_option, pause_option, finish_option # [INPUT HANDLING] Globals
    global waiting_for_bind, ai_count, difficulty_index # [INPUT HANDLING] Globals
    global sound_on, music_on # [INPUT HANDLING] Globals

    try: # [INPUT HANDLING] Try block
        k = key.decode("utf-8").lower() # [INPUT HANDLING] Decode key
    except (UnicodeDecodeError, AttributeError): # [INPUT HANDLING] Except
        return # [INPUT HANDLING] Return

    now = time.perf_counter() # [INPUT HANDLING] Get time

    if k == "\x1b":  # ESC # [INPUT HANDLING] Check ESC
        quit_requested = True # [INPUT HANDLING] Set quit
        return # [INPUT HANDLING] Return

    if waiting_for_bind is not None: # [INPUT HANDLING] Check bind
        if len(k) == 1 and k.isprintable(): # [INPUT HANDLING] Check valid
            # Swap keybinds if key already assigned # [INPUT HANDLING] Comment
            for action, bound in list(keybinds.items()): # [INPUT HANDLING] Loop binds
                if bound == k: # [INPUT HANDLING] Check match
                    keybinds[action] = keybinds[waiting_for_bind] # [INPUT HANDLING] Swap
            keybinds[waiting_for_bind] = k # [INPUT HANDLING] Set bind
            waiting_for_bind = None # [INPUT HANDLING] Reset wait
            save_profile() # [INPUT HANDLING] Save profile
        return # [INPUT HANDLING] Return

    if game_state == "menu": # [INPUT HANDLING] Check menu
        if k == "\r":  # Enter # [INPUT HANDLING] Check Enter
            start_race() # [INPUT HANDLING] Start race
        return # [INPUT HANDLING] Return

    if game_state == "countdown": # [INPUT HANDLING] Check countdown
        return # [INPUT HANDLING] Return

    if game_state == "pause": # [INPUT HANDLING] Check pause
        if k == "p" or k == "\r": # [INPUT HANDLING] Check key
            if k == "p": # [INPUT HANDLING] Check P
                game_state = "race" # [INPUT HANDLING] Set state
            elif k == "\r": # [INPUT HANDLING] Check Enter
                if pause_option == 0: # [INPUT HANDLING] Check option
                    game_state = "race" # [INPUT HANDLING] Set state
                elif pause_option == 1: # [INPUT HANDLING] Check option
                    start_race() # [INPUT HANDLING] Start race
                elif pause_option == 2: # [INPUT HANDLING] Check option
                    game_state = "menu" # [INPUT HANDLING] Set state
        return # [INPUT HANDLING] Return

    if game_state == "crash": # [INPUT HANDLING] Check crash
        if k == "r" or k == "\r": # [INPUT HANDLING] Check key
            start_race() # [INPUT HANDLING] Start race
        elif k == "l": # [INPUT HANDLING] Check L
            lives = min(5, score["tokens"] // 30) # [INPUT HANDLING] Calc lives
            if lives > 0: # [INPUT HANDLING] Check lives
                score["tokens"] -= 30 # [INPUT HANDLING] Deduct tokens
                score["damage"] = 0.0 # [INPUT HANDLING] Reset damage
                player["speed"] = 30.0 # [INPUT HANDLING] Set speed
                global respawn_invuln_timer # [INPUT HANDLING] Global
                respawn_invuln_timer = RESPAWN_INVULN_DURATION # [INPUT HANDLING] Set timer
                game_state = "race" # [INPUT HANDLING] Set state
                show_banner("RESPAWNED!") # [INPUT HANDLING] Show banner
        elif k == "m": # [INPUT HANDLING] Check M
            game_state = "menu" # [INPUT HANDLING] Set state
        return # [INPUT HANDLING] Return

    if game_state == "finish" or race["done"]: # [INPUT HANDLING] Check finish
        if k == "\r": # [INPUT HANDLING] Check Enter
            if finish_option == 0: # [INPUT HANDLING] Check option
                start_race() # [INPUT HANDLING] Start race
            elif finish_option == 1: # [INPUT HANDLING] Check option
                if level_index + 1 < unlocked_levels: # [INPUT HANDLING] Check unlock
                    change_level(1) # [INPUT HANDLING] Change level
                start_race() # [INPUT HANDLING] Start race
            elif finish_option == 2: # [INPUT HANDLING] Check option
                game_state = "menu" # [INPUT HANDLING] Set state
        elif k == "m": # [INPUT HANDLING] Check M
            game_state = "menu" # [INPUT HANDLING] Set state
        return # [INPUT HANDLING] Return

    if k == "p": # [INPUT HANDLING] Check P
        game_state = "pause" # [INPUT HANDLING] Set state
        pause_option = 0 # [INPUT HANDLING] Set option
        return # [INPUT HANDLING] Return

    if k == "r": # [INPUT HANDLING] Check R
        start_race() # [INPUT HANDLING] Start race
        return # [INPUT HANDLING] Return

    if k == "m": # [INPUT HANDLING] Check M
        game_state = "menu" # [INPUT HANDLING] Set state
        return # [INPUT HANDLING] Return

    if k == "c": # [INPUT HANDLING] Check C
        camera_mode = "fpp" if camera_mode == "tpp" else "tpp" # [INPUT HANDLING] Toggle camera
        return # [INPUT HANDLING] Return

    # Keybind-based controls # [INPUT HANDLING] Comment
    if k == keybinds["throttle"]: # [INPUT HANDLING] Check throttle
        hold_control("up", now, sticky=True) # [INPUT HANDLING] Hold up
        controls["down"] = False # [INPUT HANDLING] Reset down
        control_until["down"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif k == keybinds["brake"]: # [INPUT HANDLING] Check brake
        hold_control("down", now, sticky=True) # [INPUT HANDLING] Hold down
        controls["up"] = False # [INPUT HANDLING] Reset up
        control_until["up"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif k == keybinds["left"]: # [INPUT HANDLING] Check left
        hold_control("left", now) # [INPUT HANDLING] Hold left
        controls["right"] = False # [INPUT HANDLING] Reset right
        control_until["right"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif k == keybinds["right"]: # [INPUT HANDLING] Check right
        hold_control("right", now) # [INPUT HANDLING] Hold right
        controls["left"] = False # [INPUT HANDLING] Reset left
        control_until["left"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif k == " ": # [INPUT HANDLING] Check Space
        controls["left"] = False # [INPUT HANDLING] Reset left
        controls["right"] = False # [INPUT HANDLING] Reset right
        control_until["left"] = 0.0 # [INPUT HANDLING] Reset timeout
        control_until["right"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif k == "x": # [INPUT HANDLING] Check X
        controls["up"] = False # [INPUT HANDLING] Reset up
        controls["down"] = False # [INPUT HANDLING] Reset down
        control_until["up"] = 0.0 # [INPUT HANDLING] Reset timeout
        control_until["down"] = 0.0 # [INPUT HANDLING] Reset timeout

def special(key, _x, _y): # [INPUT HANDLING] Define special
    """Handle special keys (arrows, function keys).""" # [INPUT HANDLING] Docstring
    global menu_option, pause_option, finish_option # [INPUT HANDLING] Globals
    global ai_count, difficulty_index, waiting_for_bind # [INPUT HANDLING] Globals
    global sound_on, music_on # [INPUT HANDLING] Globals

    now = time.perf_counter() # [INPUT HANDLING] Get time

    if game_state == "menu": # [INPUT HANDLING] Check menu
        if key == GLUT_KEY_UP: # [INPUT HANDLING] Check Up
            menu_option = max(0, menu_option - 1) # [INPUT HANDLING] Dec option
        elif key == GLUT_KEY_DOWN: # [INPUT HANDLING] Check Down
            menu_option = min(8, menu_option + 1) # [INPUT HANDLING] Inc option
        elif key == GLUT_KEY_LEFT or key == GLUT_KEY_RIGHT: # [INPUT HANDLING] Check Left/Right
            direction = 1 if key == GLUT_KEY_RIGHT else -1 # [INPUT HANDLING] Set dir
            if menu_option == 0: # [INPUT HANDLING] Check option
                change_level(direction) # [INPUT HANDLING] Change level
            elif menu_option == 1: # [INPUT HANDLING] Check option
                ai_count = clamp(ai_count + direction, 2, 12) # [INPUT HANDLING] Set AI count
                save_profile() # [INPUT HANDLING] Save profile
            elif menu_option == 2: # [INPUT HANDLING] Check option
                difficulty_index = (difficulty_index + direction) % len(DIFFICULTY_PRESETS) # [INPUT HANDLING] Set diff
                save_profile() # [INPUT HANDLING] Save profile
            elif menu_option == 3: # [INPUT HANDLING] Check option
                waiting_for_bind = "throttle" # [INPUT HANDLING] Set wait
            elif menu_option == 4: # [INPUT HANDLING] Check option
                waiting_for_bind = "brake" # [INPUT HANDLING] Set wait
            elif menu_option == 5: # [INPUT HANDLING] Check option
                waiting_for_bind = "left" # [INPUT HANDLING] Set wait
            elif menu_option == 6: # [INPUT HANDLING] Check option
                waiting_for_bind = "right" # [INPUT HANDLING] Set wait
            elif menu_option == 7: # [INPUT HANDLING] Check option
                sound_on = not sound_on # [INPUT HANDLING] Toggle sound
                save_profile() # [INPUT HANDLING] Save profile
            elif menu_option == 8: # [INPUT HANDLING] Check option
                music_on = not music_on # [INPUT HANDLING] Toggle music
                save_profile() # [INPUT HANDLING] Save profile
        return # [INPUT HANDLING] Return

    if game_state == "pause": # [INPUT HANDLING] Check pause
        if key == GLUT_KEY_UP: # [INPUT HANDLING] Check Up
            pause_option = max(0, pause_option - 1) # [INPUT HANDLING] Dec option
        elif key == GLUT_KEY_DOWN: # [INPUT HANDLING] Check Down
            pause_option = min(2, pause_option + 1) # [INPUT HANDLING] Inc option
        return # [INPUT HANDLING] Return

    if game_state == "finish" or race["done"]: # [INPUT HANDLING] Check finish
        if key in (GLUT_KEY_LEFT, GLUT_KEY_UP): # [INPUT HANDLING] Check Left/Up
            finish_option = max(0, finish_option - 1) # [INPUT HANDLING] Dec option
        elif key in (GLUT_KEY_RIGHT, GLUT_KEY_DOWN): # [INPUT HANDLING] Check Right/Down
            finish_option = min(2, finish_option + 1) # [INPUT HANDLING] Inc option
        return # [INPUT HANDLING] Return

    # Racing controls # [INPUT HANDLING] Comment
    if key == GLUT_KEY_UP: # [INPUT HANDLING] Check Up
        hold_control("up", now, sticky=True) # [INPUT HANDLING] Hold up
        controls["down"] = False # [INPUT HANDLING] Reset down
        control_until["down"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif key == GLUT_KEY_DOWN: # [INPUT HANDLING] Check Down
        hold_control("down", now, sticky=True) # [INPUT HANDLING] Hold down
        controls["up"] = False # [INPUT HANDLING] Reset up
        control_until["up"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif key == GLUT_KEY_LEFT: # [INPUT HANDLING] Check Left
        hold_control("left", now) # [INPUT HANDLING] Hold left
        controls["right"] = False # [INPUT HANDLING] Reset right
        control_until["right"] = 0.0 # [INPUT HANDLING] Reset timeout
    elif key == GLUT_KEY_RIGHT: # [INPUT HANDLING] Check Right
        hold_control("right", now) # [INPUT HANDLING] Hold right
        controls["left"] = False # [INPUT HANDLING] Reset left
        control_until["left"] = 0.0 # [INPUT HANDLING] Reset timeout

def mouse(button, state, x, y): # [INPUT HANDLING] Define mouse
    """ # [INPUT HANDLING] Handle mouse input.
    LEFT CLICK: Activate boost (20 pts) OR Respawn after collision (50 pts) # [INPUT HANDLING] Comment
    """ # [INPUT HANDLING] Docstring end
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN: # [INPUT HANDLING] Check click
        if game_state == "race": # [INPUT HANDLING] Check race
            if respawn_prompt_timer > 0.0: # [INPUT HANDLING] Check prompt
                # Try to respawn after collision # [INPUT HANDLING] Comment
                if not attempt_respawn(): # [INPUT HANDLING] Try respawn
                    show_banner(f"NEED {RESPAWN_COST} TOKENS TO RESPAWN") # [INPUT HANDLING] Show banner
            else: # [INPUT HANDLING] Else
                # Try to activate boost # [INPUT HANDLING] Comment
                if not activate_player_boost(): # [INPUT HANDLING] Try boost
                    show_banner(f"NEED {BOOST_COST} TOKENS FOR BOOST") # [INPUT HANDLING] Show banner

# ============================================================================= # [SECTION] Separator
# PROFILE PERSISTENCE # [SECTION] Profile Persistence section start
# ============================================================================= # [SECTION] Separator

def profile_path(): # [PROFILE I/O] Define profile_path
    """Get path to profile file.""" # [PROFILE I/O] Docstring
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), PROFILE_FILE) # [PROFILE I/O] Return path

def load_profile(): # [PROFILE I/O] Define load_profile
    """Load player profile from disk.""" # [PROFILE I/O] Docstring
    global total_tokens_bank, unlocked_levels, best_times, best_lap_times # [PROFILE I/O] Globals
    global ghost_laps, ai_count, difficulty_index, keybinds # [PROFILE I/O] Globals
    global sound_on, music_on, level_index, level_name # [PROFILE I/O] Globals

    path = profile_path() # [PROFILE I/O] Get path
    if not os.path.exists(path): # [PROFILE I/O] Check exists
        return # [PROFILE I/O] Return

    try: # [PROFILE I/O] Try block
        with open(path, "r", encoding="utf-8") as f: # [PROFILE I/O] Open file
            data = json.load(f) # [PROFILE I/O] Load JSON

        total_tokens_bank = int(data.get("total_tokens_bank", 0)) # [PROFILE I/O] Load tokens
        unlocked_levels = clamp(int(data.get("unlocked_levels", 1)), 1, len(LEVEL_PRESETS)) # [PROFILE I/O] Load unlocks

        # Best times # [PROFILE I/O] Comment
        best_times = {} # [PROFILE I/O] Init dict
        raw_bt = data.get("best_times", {}) # [PROFILE I/O] Get raw
        if isinstance(raw_bt, dict): # [PROFILE I/O] Check type
            for k, v in raw_bt.items(): # [PROFILE I/O] Loop items
                try: # [PROFILE I/O] Try
                    best_times[str(k)] = int(v) # [PROFILE I/O] Set time
                except (ValueError, TypeError): # [PROFILE I/O] Except
                    continue # [PROFILE I/O] Skip

        # Best lap times # [PROFILE I/O] Comment
        best_lap_times = {} # [PROFILE I/O] Init dict
        raw_blt = data.get("best_lap_times", {}) # [PROFILE I/O] Get raw
        if isinstance(raw_blt, dict): # [PROFILE I/O] Check type
            for k, v in raw_blt.items(): # [PROFILE I/O] Loop items
                try: # [PROFILE I/O] Try
                    best_lap_times[str(k)] = int(v) # [PROFILE I/O] Set time
                except (ValueError, TypeError): # [PROFILE I/O] Except
                    continue # [PROFILE I/O] Skip

        # Ghost laps # [PROFILE I/O] Comment
        ghost_laps = {} # [PROFILE I/O] Init dict
        raw_gl = data.get("ghost_laps", {}) # [PROFILE I/O] Get raw
        if isinstance(raw_gl, dict): # [PROFILE I/O] Check type
            for lvl, arr in raw_gl.items(): # [PROFILE I/O] Loop items
                if not isinstance(arr, list): # [PROFILE I/O] Check type
                    continue # [PROFILE I/O] Skip
                cleaned = [] # [PROFILE I/O] Init list
                for entry in arr: # [PROFILE I/O] Loop entries
                    if isinstance(entry, list) and len(entry) == 2: # [PROFILE I/O] Check type
                        try: # [PROFILE I/O] Try
                            cleaned.append((float(entry[0]), float(entry[1]))) # [PROFILE I/O] Append
                        except (ValueError, TypeError): # [PROFILE I/O] Except
                            continue # [PROFILE I/O] Skip
                if cleaned: # [PROFILE I/O] Check valid
                    ghost_laps[str(lvl)] = cleaned # [PROFILE I/O] Set ghost

        ai_count = clamp(int(data.get("ai_count", NUM_AI)), 2, 12) # [PROFILE I/O] Load AI count
        difficulty_index = int(data.get("difficulty_index", 1)) % len(DIFFICULTY_PRESETS) # [PROFILE I/O] Load diff
        sound_on = bool(data.get("sound_on", True)) # [PROFILE I/O] Load sound
        music_on = bool(data.get("music_on", True)) # [PROFILE I/O] Load music

        # Keybinds # [PROFILE I/O] Comment
        raw_binds = data.get("keybinds", {}) # [PROFILE I/O] Get raw
        if isinstance(raw_binds, dict): # [PROFILE I/O] Check type
            for action in keybinds: # [PROFILE I/O] Loop actions
                value = raw_binds.get(action) # [PROFILE I/O] Get value
                if isinstance(value, str) and len(value) == 1: # [PROFILE I/O] Check type
                    keybinds[action] = value.lower() # [PROFILE I/O] Set bind

        loaded_level = clamp(int(data.get("level_index", 0)), 0, unlocked_levels - 1) # [PROFILE I/O] Load level
        level_index = loaded_level # [PROFILE I/O] Set index
        level_name = LEVEL_PRESETS[level_index][0] # [PROFILE I/O] Set name

    except (OSError, json.JSONDecodeError, ValueError): # [PROFILE I/O] Except
        pass # [PROFILE I/O] Pass

def save_profile(): # [PROFILE I/O] Define save_profile
    """Save player profile to disk.""" # [PROFILE I/O] Docstring
    data = { # [PROFILE I/O] Init data
        "total_tokens_bank": total_tokens_bank, # [PROFILE I/O] Set tokens
        "unlocked_levels": unlocked_levels, # [PROFILE I/O] Set unlocks
        "best_times": best_times, # [PROFILE I/O] Set times
        "best_lap_times": best_lap_times, # [PROFILE I/O] Set laps
        "ghost_laps": ghost_laps, # [PROFILE I/O] Set ghosts
        "level_index": level_index, # [PROFILE I/O] Set index
        "ai_count": ai_count, # [PROFILE I/O] Set AI count
        "difficulty_index": difficulty_index, # [PROFILE I/O] Set diff
        "keybinds": keybinds, # [PROFILE I/O] Set binds
        "sound_on": sound_on, # [PROFILE I/O] Set sound
        "music_on": music_on, # [PROFILE I/O] Set music
    } # [PROFILE I/O] End data
    try: # [PROFILE I/O] Try block
        with open(profile_path(), "w", encoding="utf-8") as f: # [PROFILE I/O] Open file
            json.dump(data, f, indent=2) # [PROFILE I/O] Save JSON
    except OSError: # [PROFILE I/O] Except
        pass # [PROFILE I/O] Pass

# ============================================================================= # [SECTION] Separator
# ENTRY POINT # [SECTION] Entry Point section start
# ============================================================================= # [SECTION] Separator

def main(): # [ENTRY POINT] Define main
    """Main entry point.""" # [ENTRY POINT] Docstring
    global last_time, minimap_points # [ENTRY POINT] Globals

    load_profile() # [ENTRY POINT] Load profile
    build_track() # [ENTRY POINT] Build track
    minimap_points = build_minimap_points() # [ENTRY POINT] Build minimap

    last_time = time.perf_counter() # [ENTRY POINT] Set time
    race["lap_start"] = last_time # [ENTRY POINT] Set start

    glutInit(sys.argv) # [ENTRY POINT] Init GLUT
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA) # [ENTRY POINT] Set display mode
    glutInitWindowSize(WIDTH, HEIGHT) # [ENTRY POINT] Set window size
    glutInitWindowPosition(100, 100) # [ENTRY POINT] Set window pos
    glutCreateWindow(TITLE) # [ENTRY POINT] Create window

    glutDisplayFunc(display) # [ENTRY POINT] Set display func
    glutIdleFunc(animate) # [ENTRY POINT] Set idle func
    glutKeyboardFunc(keyboard) # [ENTRY POINT] Set keyboard func
    glutSpecialFunc(special) # [ENTRY POINT] Set special func
    glutMouseFunc(mouse) # [ENTRY POINT] Set mouse func

    glutMainLoop() # [ENTRY POINT] Start loop

if __name__ == "__main__": # [ENTRY POINT] Check main
    main() # [ENTRY POINT] Call main
