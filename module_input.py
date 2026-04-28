# ========================================================
# READ-ONLY REFERENCE MODULE
# This file contains extracted code for study purposes.
# The actual game runs entirely from main.py.
# ========================================================

def keyboard(key, _x, _y):
    """Handle keyboard input."""
    global quit_requested, camera_mode, game_state
    global menu_option, pause_option, finish_option
    global waiting_for_bind, ai_count, difficulty_index
    global sound_on, music_on

    try:
        k = key.decode("utf-8").lower()
    except (UnicodeDecodeError, AttributeError):
        return

    now = time.perf_counter()

    if k == "\x1b":  # ESC
        quit_requested = True
        return

    if waiting_for_bind is not None:
        if len(k) == 1 and k.isprintable():
            # Swap keybinds if key already assigned
            for action, bound in list(keybinds.items()):
                if bound == k:
                    keybinds[action] = keybinds[waiting_for_bind]
            keybinds[waiting_for_bind] = k
            waiting_for_bind = None
            save_profile()
        return

    if game_state == "menu":
        if k == "\r":  # Enter
            start_race()
        return

    if game_state == "countdown":
        return

    if game_state == "pause":
        if k == "p" or k == "\r":
            if k == "p":
                game_state = "race"
            elif k == "\r":
                if pause_option == 0:
                    game_state = "race"
                elif pause_option == 1:
                    start_race()
                elif pause_option == 2:
                    game_state = "menu"
        return

    if game_state == "crash":
        if k == "r" or k == "\r":
            start_race()
        elif k == "l":
            lives = min(5, score["tokens"] // 30)
            if lives > 0:
                score["tokens"] -= 30
                score["damage"] = 0.0
                player["speed"] = 30.0
                global respawn_invuln_timer
                respawn_invuln_timer = RESPAWN_INVULN_DURATION
                game_state = "race"
                show_banner("RESPAWNED!")
        elif k == "m":
            game_state = "menu"
        return

    if game_state == "finish" or race["done"]:
        if k == "\r":
            if finish_option == 0:
                start_race()
            elif finish_option == 1:
                if level_index + 1 < unlocked_levels:
                    change_level(1)
                start_race()
            elif finish_option == 2:
                game_state = "menu"
        elif k == "m":
            game_state = "menu"
        return

    if k == "p":
        game_state = "pause"
        pause_option = 0
        return

    if k == "r":
        start_race()
        return

    if k == "m":
        game_state = "menu"
        return

    if k == "c":
        camera_mode = "fpp" if camera_mode == "tpp" else "tpp"
        return

    # Keybind-based controls
    if k == keybinds["throttle"]:
        hold_control("up", now, sticky=True)
        controls["down"] = False
        control_until["down"] = 0.0
    elif k == keybinds["brake"]:
        hold_control("down", now, sticky=True)
        controls["up"] = False
        control_until["up"] = 0.0
    elif k == keybinds["left"]:
        hold_control("left", now)
        controls["right"] = False
        control_until["right"] = 0.0
    elif k == keybinds["right"]:
        hold_control("right", now)
        controls["left"] = False
        control_until["left"] = 0.0
    elif k == " ":
        controls["left"] = False
        controls["right"] = False
        control_until["left"] = 0.0
        control_until["right"] = 0.0
    elif k == "x":
        controls["up"] = False
        controls["down"] = False
        control_until["up"] = 0.0
        control_until["down"] = 0.0

