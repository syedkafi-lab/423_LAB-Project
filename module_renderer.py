# ========================================================
# READ-ONLY REFERENCE MODULE
# This file contains extracted code for study purposes.
# The actual game runs entirely from main.py.
# ========================================================

def draw_car(x, y, scale, color, yaw=0.0):
    """Draw player car (third-person view)."""
    w = 24.0 * scale
    h = 14.0 * scale
    yaw_shift = clamp(yaw, -1.0, 1.0) * w * 0.28

    def skew_quad(cx, y0, y1, half_w0, half_w1, col):
        glColor3f(col[0], col[1], col[2])
        glBegin(GL_QUADS)
        glVertex2f(cx - half_w0, y0)
        glVertex2f(cx + half_w0, y0)
        glVertex2f(cx + yaw_shift + half_w1, y1)
        glVertex2f(cx + yaw_shift - half_w1, y1)
        glEnd()

    # Main body
    skew_quad(x, y, y + h, w, w, color)

    # Windshield
    skew_quad(x, y + h * 0.5, y + h * 1.25, w * 0.55, w * 0.55, (0.55, 0.75, 0.95))

    # Rear window
    skew_quad(x, y + h * 0.15, y + h * 0.48, w * 0.35, w * 0.35, (0.45, 0.65, 0.85))

    # Wheels
    skew_quad(x - w * 0.70, y - h * 0.15, y + h * 0.35, w * 0.15, w * 0.15, (0.08, 0.08, 0.08))
    skew_quad(x + w * 0.70, y - h * 0.15, y + h * 0.35, w * 0.15, w * 0.15, (0.08, 0.08, 0.08))

    # Taillights
    skew_quad(x - w * 0.575, y + h * 0.15, y + h * 0.35, w * 0.125, w * 0.125, (0.9, 0.15, 0.15))
    skew_quad(x + w * 0.575, y + h * 0.15, y + h * 0.35, w * 0.125, w * 0.125, (0.9, 0.15, 0.15))

    # Spoiler
    skew_quad(x, y + h * 0.6, y + h * 0.72, w * 0.9, w * 0.9, color)
    skew_quad(x - w * 0.8, y + h * 0.55, y + h * 0.65, w * 0.05, w * 0.05, (0.2, 0.2, 0.2))
    skew_quad(x + w * 0.8, y + h * 0.55, y + h * 0.65, w * 0.05, w * 0.05, (0.2, 0.2, 0.2))

def draw_world_entities(palette):
    """Draw tokens, props, opponents, and ghost back-to-front."""
    for ent in collect_visible_entities(palette):
        p = ent["p"]
        if ent["kind"] == "token":
            s = max(12.0, p["scale"] * 36000.0)
            token_col = ent["token_col"]
            anim = math.sin(world_time * 0.4 + ent["anim_offset"]) * 0.2 + 0.8
            col = (token_col[0] * anim, token_col[1] * anim, token_col[2] * anim)
            cx, cy = p["x"], p["y"] + s * 0.3
            spin = max(0.1, abs(math.sin(world_time * 2.0 + ent["anim_offset"])))
            draw_circle_outline(cx, cy, s * 0.4 * spin, col, segments=12, radius_y=s * 0.4)
            if s > 20.0:
                draw_text(cx - s * 0.25, cy + s * 0.65, max(1.0, s * 0.08), "10", (0.98, 0.95, 0.78))
            continue

        if ent["kind"] == "prop":
            s = max(3.5, p["scale"] * 14000.0)
            col = ent["color"]
            prop_kind = ent["prop_kind"]
            if prop_kind == 0:  # Tree
                trunk_w = s * 0.15
                quad(p["x"] - trunk_w, p["y"], p["x"] + trunk_w, p["y"] + s * 0.6, (0.45, 0.3, 0.15))
                quad(p["x"] - s * 0.45, p["y"] + s * 0.4, p["x"] + s * 0.45, p["y"] + s * 1.5, col)
            elif prop_kind == 1:  # Bush
                quad(p["x"] - s * 0.5, p["y"], p["x"] + s * 0.5, p["y"] + s * 0.6, col)
                quad(p["x"] - s * 0.3, p["y"] + s * 0.2, p["x"] + s * 0.3, p["y"] + s * 0.75, (0.18, 0.46, 0.16))
            elif prop_kind == 2:  # Sign
                pw = s * 0.08
                quad(p["x"] - pw, p["y"], p["x"] + pw, p["y"] + s * 0.8, (0.55, 0.5, 0.45))
                quad(p["x"] - s * 0.3, p["y"] + s * 0.6, p["x"] + s * 0.3, p["y"] + s * 1.1, col)
            elif prop_kind == 3:  # Rock
                quad(p["x"] - s * 0.35, p["y"], p["x"] + s * 0.35, p["y"] + s * 0.7, col)
            else:  # Building
                quad(p["x"] - s * 0.5, p["y"], p["x"] + s * 0.5, p["y"] + s * 1.2, col)
                if not atmosphere["is_night"]:
                    for wx in range(-3, 4):
                        for wy in range(2, 10, 3):
                            if (wx + wy) % 2 == 0:
                                quad(p["x"] + wx * s * 0.12, p["y"] + wy * s * 0.1,
                                     p["x"] + (wx + 1) * s * 0.12, p["y"] + (wy + 2) * s * 0.1, (0.3, 0.35, 0.4))
            continue

        car_scale = max(0.24, p["w"] * 0.016)
        draw_car(p["x"], p["y"], car_scale, ent["color"])

