# ========================================================
# READ-ONLY REFERENCE MODULE
# This file contains extracted code for study purposes.
# The actual game runs entirely from main.py.
# ========================================================

def draw_hud(mix):
    """
    Retro arcade HUD strip closely matching reference proportions.
    """
    # Top-middle race timer
    global race_frame
    elapsed_sec = race_frame / 60.0
    mins = int(elapsed_sec // 60)
    secs = int(elapsed_sec % 60)
    ms = int((elapsed_sec * 100) % 100)
    timer_str = f"TIME {mins:02d}:{secs:02d}.{ms:02d}"
    
    timer_w = len(timer_str) * 15
    quad(WIDTH * 0.5 - timer_w/2 - 20, HEIGHT - 50, WIDTH * 0.5 + timer_w/2 + 20, HEIGHT - 10, (0.05, 0.05, 0.08))
    quad(WIDTH * 0.5 - timer_w/2 - 17, HEIGHT - 47, WIDTH * 0.5 + timer_w/2 + 17, HEIGHT - 13, (0.1, 0.1, 0.15))
    draw_text(WIDTH * 0.5 - timer_w/2, HEIGHT - 38, 2.0, timer_str, (0.98, 0.88, 0.12))

    hud_w = 780
    hud_h = 46
    x0 = (WIDTH - hud_w) * 0.5
    y0 = 10
    x1 = x0 + hud_w
    y1 = y0 + hud_h

    # Outer frame + thin bright border + dark panel.
    quad(x0 - 3, y0 - 3, x1 + 3, y1 + 3, (0.62, 0.62, 0.67))
    quad(x0 - 1, y0 - 1, x1 + 1, y1 + 1, (0.93, 0.93, 0.96))
    quad(x0, y0, x1, y1, (0.01, 0.01, 0.03))
    quad(x0 + 2, y0 + 2, x1 - 2, y1 - 2, (0.06, 0.06, 0.09))

    speed_mph = int(player["speed"] * 3.0)
    if speed_mph <= 10: gear = 1
    elif speed_mph <= 20: gear = 2
    elif speed_mph <= 40: gear = 3
    elif speed_mph <= 70: gear = 4
    elif speed_mph <= 100: gear = 5
    else: gear = 6
    
    pos = player_position()
    current_lap = min(race["laps"] + 1, race["max_laps"])
    token_goal = 20
    token_count = clamp(score["tokens"], 0, token_goal)

    # Left rank plate (compact, like reference).
    lx0, lx1 = x0 + 8, x0 + 126
    ly0, ly1 = y0 + 6, y1 - 6
    quad(lx0, ly0, lx1, ly1, (0.86, 0.86, 0.9))
    quad(lx0 + 2, ly0 + 2, lx1 - 2, ly1 - 2, (0.03, 0.03, 0.05))
    
    draw_number(lx0 + 40, ly0 + 3, 4.0, pos, 1, (0.98, 0.98, 0.98))
    suffix = "TH"
    if pos == 1: suffix = "ST"
    elif pos == 2: suffix = "ND"
    elif pos == 3: suffix = "RD"
    draw_text(lx0 + 68, ly0 + 10, 2.0, suffix, (0.98, 0.98, 0.98))

    # Center icons and stacked counters.
    cx = lx1 + 18
    iy_top = y0 + 28
    iy_mid = y0 + 14
    iy_bot = y0

    # Top pink car-like icon.
    quad(cx, iy_top, cx + 20, iy_top + 7, (0.95, 0.35, 0.75))
    quad(cx + 3, iy_top + 7, cx + 17, iy_top + 10, (0.95, 0.35, 0.75))
    draw_text(cx + 30, iy_top - 1, 1.3, f"L:{current_lap}/{race['max_laps']}", (0.98, 0.98, 0.98))

    # Mid token icon.
    quad(cx + 2, iy_mid + 1, cx + 12, iy_mid + 11, (0.95, 0.86, 0.18))
    quad(cx + 5, iy_mid + 4, cx + 9, iy_mid + 8, (0.72, 0.18, 0.62))
    draw_text(cx + 30, iy_mid, 1.3, f"T:{score['tokens']}", (0.98, 0.98, 0.98))
    
    # Bottom lives icon.
    lives = min(5, score["tokens"] // 30)
    quad(cx + 2, iy_bot + 1, cx + 12, iy_bot + 11, (0.2, 0.8, 0.2))
    quad(cx + 5, iy_bot + 4, cx + 9, iy_bot + 8, (0.9, 0.9, 0.9))
    draw_text(cx + 30, iy_bot, 1.3, f"HP:{lives}/5", (0.98, 0.98, 0.98))

    # Right gear/speed box (contained and compact).
    spx0, spx1 = x1 - 252, x1 - 96
    spy0, spy1 = y0 + 6, y1 - 6
    quad(spx0, spy0, spx1, spy1, (0.9, 0.9, 0.94))
    quad(spx0 + 2, spy0 + 2, spx1 - 2, spy1 - 2, (0.02, 0.02, 0.04))

    # Gear on left side of speed box.
    draw_text(spx0 + 10, spy0 + 15, 2.0, "G", (0.88, 0.88, 0.92))
    draw_number(spx0 + 25, spy0 + 3, 4.0, gear, 1, (0.98, 0.98, 0.98))

    # Speed readout centered in box.
    draw_number(spx0 + 60, spy0 + 3, 4.0, speed_mph, 3, (0.98, 0.98, 0.98))
    draw_text(spx0 + 135, spy0 + 10, 1.2, "MPH", (0.98, 0.98, 0.98))

    # Right-side bar stack.
    mx0, mx1 = x1 - 88, x1 - 18
    my0, my1 = y0 + 7, y1 - 7
    quad(mx0, my0, mx1, my1, (0.1, 0.1, 0.12))
    bar_n = 12
    fill = int(clamp(player["speed"] / max(1.0, BOOST_SPEED_CAP), 0.0, 1.0) * bar_n + 0.5)
    bw = (mx1 - mx0 - 8) / float(bar_n)
    for i in range(bar_n):
        bx0 = mx0 + 4 + i * bw
        bx1 = bx0 + bw - 1.0
        if i < fill:
            if i < 7:
                col = (0.97, 0.97, 0.97)
            elif i < 10:
                col = (0.98, 0.82, 0.2)
            elif i == 10:
                col = (0.95, 0.36, 0.75)
            else:
                col = (0.95, 0.18, 0.18)
        else:
            col = (0.22, 0.22, 0.26)
        quad(bx0, my0 + 3, bx1, my1 - 3, col)

    # Mechanical-style speedometer (Required for Animated HUD feature)
    draw_speedometer(x1 - 300, y0 + 23, 20)

def draw_speedometer(cx, cy, radius):
    """Draw mechanical-style speedometer with animated needle."""
    # Background
    bg_col = (0.08, 0.08, 0.12)
    border_col = (0.25, 0.25, 0.3)

    # Circular background
    for i in range(20):
        a = (i / 20) * 2.0 * math.pi
        x1 = cx + math.cos(a) * radius
        y1 = cy + math.sin(a) * radius
        x2 = cx + math.cos(a) * (radius - 3)
        y2 = cy + math.sin(a) * (radius - 3)
        glBegin(GL_LINES)
        glColor3f(border_col[0], border_col[1], border_col[2])
        glVertex2f(x1, y1)
        glVertex2f(x2, y2)
        glEnd()

    # Inner circle (drawn as octagon for efficiency)
    draw_circle_outline(cx, cy, radius - 5, bg_col)

    # Speed tick marks
    speed_disp = int(player["speed"] * 3.0)
    max_display = 200

    for tick in range(12):
        ta = -2.356 + tick * (2.356 * 2 / 11.0)  # -135 to +135 degrees
        tx1 = cx + math.cos(ta) * (radius - 8)
        ty1 = cy + math.sin(ta) * (radius - 8)
        tx2 = cx + math.cos(ta) * (radius - 2)
        ty2 = cy + math.sin(ta) * (radius - 2)
        col = (0.9, 0.2, 0.2) if tick >= 10 else (0.5, 0.5, 0.55)
        line(tx1, ty1, tx2, ty2, col)

    # Needle
    needle_angle = -2.356 + min(1.0, speed_disp / float(max_display)) * (2.356 * 2)
    nx = cx + math.cos(needle_angle) * (radius - 10)
    ny = cy + math.sin(needle_angle) * (radius - 10)
    glLineWidth(2.5)
    line(cx, cy, nx, ny, (1.0, 0.2, 0.2))
    glLineWidth(1.0)

    # Center cap
    quad(cx - 5, cy - 5, cx + 5, cy + 5, (0.85, 0.85, 0.85))

