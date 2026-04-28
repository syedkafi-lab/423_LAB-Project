# INITIAL D: Arcade Racer Manual

Welcome to Initial D! This document outlines all of the controls, mechanics, and features currently implemented in the game. 

---

## 🎮 Controls

### Movement
* **W / Up Arrow:** Accelerate
* **S / Down Arrow:** Brake / Reverse
* **A / Left Arrow:** Steer Left
* **D / Right Arrow:** Steer Right

### Actions
* **Left Mouse Click:** Activate Boost (Requires 10 Tokens).
* **V:** Toggle Camera View (Third-Person / First-Person).
* **P / Enter:** Pause Game / Resume Game.
* **Esc:** Pause Game / Return to Menu.

### Crash State Controls
When your car is completely destroyed (Damage reaches 100%), you have two choices:
* **L (Respawn):** If you have at least 1 Life, press `L` to immediately consume the life, repair your car, and resume the race from where you crashed!
* **R / Enter (Restart):** Forfeit the current race and restart from the beginning.

---

## ⚙️ Core Mechanics & Features

### 1. Economy: Tokens & Lives
* **Tokens:** Glowing rings scattered across the track. Driving through them increases your token count. 
* **Lives System:** Your token count is dynamically converted into **Lives**. Every **30 Tokens** you hold grants you **1 Life** (up to a maximum of 5 Lives). 
* **Respawning:** If you crash and destroy your car, you can spend 1 Life (30 Tokens) to instantly revive on the track, gaining brief invulnerability and a 30 MPH coasting speed to get back into the race quickly without restarting.

### 2. Rocket Boost System
* Activating a boost costs **10 Tokens**.
* For **5 seconds**, your car will rocket to an incredible 5x top speed. 
* **Superhuman Grip:** During a boost, the physics engine disables massive centrifugal forces and drifting slip, ensuring you maintain perfect, sturdy control of the car at 265+ MPH.
* AI opponents will immediately abort any attempts to block you out of fear when you are boosting.

### 3. Dynamic AI & Difficulty Scaling
The game features 4 selectable difficulties on the Main Menu: **Easy, Normal, Hard, and Expert**.
* **Base Speed:** The AI has a slightly lower absolute top-speed cap than the player, meaning if you drive perfectly, you can naturally overtake them on straights.
* **Easy Mode:** Opponents are docile. They have heavily reduced rubber-banding catchup speeds and will **never** intentionally weave into your lane to block you.
* **Normal Mode:** Standard rubber-banding and a 1% chance to initiate an aggressive block when you try to overtake them.
* **Hard & Expert Modes:** Brutal catch-up speeds, heavy weaving across the track, and a highly aggressive 3% chance to actively swerve and block your lane. 

### 4. Drifting & Physics
* The game uses a retro arcade physics model. Cornering at high speeds introduces lateral "slip".
* You must manage your throttle and steer against the curve to keep the car centered. 
* Hard cornering emits dynamic tire smoke (which was recently scaled down to ensure visibility of your car!).
* **Off-Roading:** Driving off the track onto the grass will inflict heavy friction penalties, slowing you down drastically. 

### 5. Collision & Damage
* **Props (Trees/Billboards):** Hitting roadside props inflicts 18% damage and cuts your speed by 65%.
* **AI Cars:** Rear-ending an opponent inflicts 12% damage, slows you down, and emits a vibrant, fiery explosion effect that dynamically changes color from bright yellow to dark red as it dissipates.
* If your damage hits 100%, your car is destroyed and you enter the Crash State. 

### 6. Progression & Win Conditions
* **The Goal:** A race consists of exactly 5 laps.
* **Unlocking the Next Level:** To successfully unlock the next tier, you must meet strict, skill-based criteria:
   1. You must finish the race in **Top 3** or better.
   2. You must finish the 5 laps under the **1-Minute** target time.
* A live race timer is located at the top-middle of the screen to help you track your pace. 

### 7. Visual Engine
* **Pseudo-3D Immediate Mode:** The game is rendered entirely in 2D using classic rasterization techniques (modeled after Sega's OutRun), scaling and shifting horizontal lines to create the illusion of 3D depth and hills. 
* **Day/Night Cycle:** The sky and environmental lighting dynamically transition as time passes.
* **Animated HUD:** A retro 16-bit arcade HUD displays your current position, laps, tokens, lives, and a mechanical 6-gear speedometer.
