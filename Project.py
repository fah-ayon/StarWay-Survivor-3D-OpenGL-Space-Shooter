from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random


# Global Variable

width, height = 800, 600
game_state = "start" 
level = 1
max_levels = 5
score = 0
player_hp = 100.0
max_hp = 100.0
fuel = 100.0
speed = 2.0
time_tick = 0.0
transition_timer = 0 


shake_amount = 0.0  #shake variable
shield_active = False

# Camera
fovY = 70
# Ship State
ship_x = 0
ship_y = 0
ship_z = -50
ship_tilt = 0
ship_speed_lat = 4.0
ship_speed_z = 3.0 

# Boss State
boss = {"active": False, "x": 0, "y": 0, "z": -2000, "hp": 100, "max_hp": 100, "type": 1}
boss_names = [
    "The Nebula Spinner", 
    "Magma Cube Cluster", 
    "Toxic Spiker", 
    "Void Twins", 
    "The Golden Sanctum"
]

# Lists
stars = []        
asteroids = []    
monsters = []     
powerups = []
bullets = []      
enemy_bullets = [] 
particles = []    
tunnel_rings = [] 

# Input State
key_state = {
    "left": False, "right": False, "up": False, "down": False,
    "w": False, "s": False 
}


# Helper Functions

def draw_sphere(radius, r=1, g=1, b=1):
    glColor3f(r, g, b)
    q = gluNewQuadric()
    gluSphere(q, radius, 12, 12)

def draw_box(size_x, size_y, size_z):
    glPushMatrix()
    glScalef(size_x, size_y, size_z)
    glutSolidCube(1)
    glPopMatrix()

def get_level_theme(lvl):
    if lvl == 1: 
        return (0.3, 0.0, 0.6) # Purple (Nebula)
    if lvl == 2: 
        return (0.6, 0.1, 0.0) # Red (Magma)
    if lvl == 3: 
        return (0.0, 0.5, 0.1) # Green (Toxic)
    if lvl == 4: 
        return (0.1, 0.1, 0.3) # Dark Blue (Void)
    if lvl == 5: 
        return (0.8, 0.6, 0.0) # Gold (Divine)
    return (0.5, 0.5, 0.5)


# Initialization

def init_data():
    global stars, asteroids, monsters, bullets, particles, tunnel_rings, powerups, enemy_bullets
    global score, player_hp, fuel, game_state, speed, time_tick, level, boss, shake_amount
    global ship_x, ship_y, ship_z, ship_tilt, key_state
    
    score = 0
    player_hp = 100.0
    fuel = 100.0
    game_state = "start"
    time_tick = 0.0
    level = 1
    shake_amount = 0.0
    speed = 2.0
    
    ship_x, ship_y, ship_z = 0, 0, -50
    ship_tilt = 0
    
    boss["active"] = False
    
    stars.clear()
    asteroids.clear()
    monsters.clear()
    bullets.clear()
    enemy_bullets.clear()
    particles.clear()
    tunnel_rings.clear()
    powerups.clear()
    
    # Reset Input
    for k in key_state: 
        key_state[k] = False
    
    for i in range(60):
        stars.append([random.randint(-600, 600), random.randint(-400, 400), random.randint(-1000, 0)])

    for i in range(15):
        tunnel_rings.append(-i * 150)
        
    for i in range(5):
        powerups.append(respawn_obj("fuel", -1500 - (i * 600)))

    spawn_enemies()

def spawn_enemies(): #spawn logic
    if boss["active"]: 
        return

    target_asteroids = 4 + level
    target_monsters = 2 + level

    while len(asteroids) < target_asteroids:
        asteroids.append(respawn_obj("asteroid", -1000 - (len(asteroids) * 300)))
        
    while len(monsters) < target_monsters:
        monsters.append(respawn_obj("monster", -1200 - (len(monsters) * 400)))

def respawn_obj(type, z_start=None): #creating obj
    x = random.randint(-160, 160) 
    y = random.randint(-120, 120)
    if z_start is None:
        z = -2500       
    else:
        z = z_start
    
    if type == "asteroid": #(x,y,z, size, rotate, speed)
        return [x, y, z, random.randint(25, 40), random.randint(1, 5), random.randint(1, 5)]
    elif type == "monster":
        return [x, y, z, 20, random.uniform(0, 3.14)]
    elif type == "fuel":
        return [x, y, z, 12]

def spawn_explosion(x, y, z, color, count=10):
    for i in range(count):
        vx = random.uniform(-3, 3)
        vy = random.uniform(-3, 3)
        vz = random.uniform(-2, 10)
        particles.append([x, y, z, vx, vy, vz, 1.0, color[0], color[1], color[2]])


# Drawing

def draw_hud():

    # HP Bar
    hp_pct = max(0, player_hp / max_hp)
    glLoadIdentity()
    glTranslatef(-35, 25, -50) 
    glColor3f(0.5, 0, 0)
    draw_box(20, 1, 0.1) 
    
    glLoadIdentity()
    glTranslatef(-44.1 + (9.8 * hp_pct), 24.5, -49)             # Left Edge: -45 * 0.98 = -44.1
    glColor3f(0, 1, 0)                                          # Half Width: 10 * 0.98 = 9.8
    draw_box(19.6 * hp_pct, 1, 0.1)                             # Y Position: 25 * 0.98 = 24.5
                                                                # Width 0.98
    if boss["active"]:
        boss_pct = max(0, boss["hp"] / boss["max_hp"])
        glLoadIdentity()
        glTranslatef(0, -17, -50) 
        glColor3f(1, 0, 0) 
        draw_box(30 * boss_pct, 1.5, 0.1)

def draw_text_overlay():
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, width, 0, height)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    glColor3f(1, 1, 1)
    
    # Top HUD
    glRasterPos2f(10, height - 30)
    for ch in f"Score: {int(score)} | Level: {level}/5":
        glutBitmapCharacter(GLUT_BITMAP_9_BY_15, ord(ch))
        
    glRasterPos2f(10, height - 50)
    for ch in f"HP: {max(0, int(player_hp))} | Fuel: {max(0, int(fuel))}%":
        glutBitmapCharacter(GLUT_BITMAP_9_BY_15, ord(ch))
        
    if shield_active:
        glColor3f(0, 1, 1)
        glRasterPos2f(10, height - 70)
        for ch in "Shild Activated (High Consumption)": glutBitmapCharacter(GLUT_BITMAP_9_BY_15, ord(ch))
    
        # Text Logic
    if game_state == "start":
        glColor3f(1, 1, 0)
        s1 = f"Level {level}: {boss_names[level-1]}"
        s2 = "Press SPACE to Start"
        
        s1_width = 0
        for c in s1:
             s1_width += glutBitmapWidth(GLUT_BITMAP_TIMES_ROMAN_24, ord(c))
        
        offset1 = s1_width / 2
        
        glRasterPos2f(width/2 - offset1, height/2 + 20)
        for ch in s1: glutBitmapCharacter(GLUT_BITMAP_TIMES_ROMAN_24, ord(ch))
        
        s2_width = 0
        for c in s2:
             s2_width += glutBitmapWidth(GLUT_BITMAP_HELVETICA_18, ord(c))
        
        offset2 = s2_width / 2
        
        glRasterPos2f(width/2 - offset2, height/2 - 20)
        for ch in s2: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))
        
    elif game_state == "game_over":
        glColor3f(1, 1, 1)
        s = "GAME OVER - Press 'R' to Restart"
        glRasterPos2f(width/2 - 160, height/2)
        for ch in s: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))
        
    elif game_state == "victory":
        s = "MISSION COMPLETED! Universe is Saved!"
        glRasterPos2f(width/2 - 165, height/2)
        for ch in s: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))
        
    elif game_state == "level_transition":
        glColor3f(1, 1, 0)
        s1 = f"VICTORY! NEXT LEVEL: {level}"
        s2 = f"Approaching: {boss_names[level-1]}"
        
        offset1 = (len(s1) * 14) / 2
        glRasterPos2f(width/2 - offset1, height/2 + 20)
        for ch in s1: glutBitmapCharacter(GLUT_BITMAP_TIMES_ROMAN_24, ord(ch))
        
        offset2 = (len(s2) * 10) / 2
        glRasterPos2f(width/2 - offset2, height/2 - 20)
        for ch in s2: glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)






def draw_boss_model():
    glPushMatrix()
    

    glTranslatef(boss["x"], boss["y"], boss["z"])
    glRotatef(time_tick * 50, 0, 0, 1)
    

    if level == 1: 
        draw_sphere(60, 0.2, 0.5, 1.0)
        glColor3f(0, 1, 1)
        for i in range(0, 360, 45):
            glPushMatrix()
            glRotatef(i, 0, 1, 0)
            glTranslatef(50, 0, 0)
            draw_box(40, 10, 10)
            glPopMatrix()
            

    elif level == 2: 
        glColor3f(1.0, 0.2, 0.0)
        glutSolidCube(60)
        glColor3f(0.5, 0, 0)
        for s in [-1, 1]:
            glPushMatrix()
            glTranslatef(s*50, 0, 0)
            glutSolidCube(30)
            glPopMatrix()
            

    elif level == 3: 
        draw_sphere(50, 0.0, 1.0, 0.0)
        glColor3f(0.6, 0.0, 0.8)
        for i in range(0, 360, 60):
            glPushMatrix()
            glRotatef(i + (time_tick*100), 1, 1, 0)
            glTranslatef(60, 0, 0)
            glScalef(3, 0.5, 0.5)
            glutSolidCube(20)
            glPopMatrix()
            

    elif level == 4: 
        glColor3f(0.1, 0.1, 0.9)
        q = gluNewQuadric()
        
        glPushMatrix()
        glTranslatef(0, 30, 0)
        glRotatef(90, 1, 0, 0)
        gluCylinder(q, 20, 20, 100, 10, 10)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(0, -30, 0)
        glRotatef(90, 1, 0, 0)
        gluCylinder(q, 20, 20, 100, 10, 10)
        glPopMatrix()


    elif level == 5: 
        draw_sphere(70, 1.0, 0.8, 0.0)
        glColor3f(1, 1, 1)
        for i in range(0, 360, 30):
            glPushMatrix()
            glRotatef(i, 0, 0, 1)
            glTranslatef(0, 90, 0)
            draw_sphere(10, 1, 1, 1)
            glPopMatrix()

    glPopMatrix()


def draw_ship():
    global ship_x, ship_y, ship_z, ship_tilt, shield_active
    #glLoadIdentity()
    glPushMatrix()
    glTranslatef(ship_x, ship_y, ship_z) 
    glRotatef(ship_tilt, 0, 0, 1) 
    
    if shield_active:
        glColor3f(0, 1, 1)
        draw_shield_sphere(25)
    
    glColor3f(0.8, 0.8, 0.9)
    glPushMatrix()
    glScalef(1, 0.4, 2.5)
    glutSolidCube(15)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, 0, 20)
    draw_sphere(6, 1, 0.5, 0)
    glPopMatrix()
    
    glColor3f(0.4, 0.4, 0.5)
    for s in [-1, 1]:
        glPushMatrix()
        glTranslatef(s * 12, 0, 5)
        glRotatef(s * -15, 0, 0, 1) 
        glScalef(3, 0.1, 1.5)
        glutSolidCube(10)
        glPopMatrix()
        
    glColor3f(1, 0, 0)
    for s in [-1, 1]:
        glPushMatrix()
        glTranslatef(s * 15, 0, -5)
        glRotatef(180, 0, 1, 0) 
        q = gluNewQuadric()
        gluCylinder(q, 1.5, 1.5, 15, 5, 5)
        glPopMatrix()
    glPopMatrix()



def draw_shield_sphere(radius):
    for i in range(0, 180, 20): 
        lat = math.radians(i - 90)
        r = radius * math.cos(lat)
        y = radius * math.sin(lat)
        
        glBegin(GL_LINE_LOOP)
        for j in range(0, 360, 15):
            lon = math.radians(j)
            x = r * math.cos(lon)
            z = r * math.sin(lon)
            glVertex3f(x, y, z)
        glEnd()

    
    for i in range(0, 360, 45): 
        glPushMatrix()
        glRotatef(i, 0, 1, 0)
        glBegin(GL_LINE_LOOP)
        for j in range(0, 360, 15):
            rad = math.radians(j)
            glVertex3f(radius * math.cos(rad), radius * math.sin(rad), 0)
        glEnd()
        glPopMatrix()


def draw_scene():
    theme = get_level_theme(level)
    
   
    glPointSize(2)
    glBegin(GL_POINTS)
    glColor3f(0.9, 0.9, 0.9)
    for s in stars:
        glVertex3f(s[0], s[1], s[2])
    glEnd()
    
    
    glColor3f(theme[0], theme[1], theme[2]) 
    glBegin(GL_POINTS)
    for z in tunnel_rings:
        radius = 350
        for i in range(0, 360, 5):
            rad = math.radians(i)
            glVertex3f(math.cos(rad) * radius, math.sin(rad) * radius, z)
    glEnd()
    
    
    if not boss["active"]:
        for a in asteroids: #asteroids transition
            glPushMatrix()
            glTranslatef(a[0], a[1], a[2])
            glRotatef((time_tick * 10 * a[4]) % 360, 1, 0, 0)
            glColor3f(0.5, 0.5, 0.5) 
            glutSolidCube(a[3])
            glPopMatrix()

        for m in monsters:  #monster transition
            glPushMatrix()
            glTranslatef(m[0], m[1], m[2])
            draw_sphere(20, 0.2, 1.0, 0.2)
            glPopMatrix()
    else:
        glPushMatrix()
        draw_boss_model()
        glPopMatrix()
        
    
    for f in powerups: #fuel transition
        glPushMatrix()
        glTranslatef(f[0], f[1], f[2])
        scale = 1.0 + 0.2 * math.sin(time_tick * 2)
        glScalef(scale, scale, scale)
        draw_sphere(f[3], 1, 1, 0) 
        glPopMatrix()

    
    glColor3f(0, 1, 1) 
    for b in bullets:
        glPushMatrix()
       
        glTranslatef(b[0], b[1], b[2]) 
        glScalef(1, 1, 8) 
        glutSolidCube(2)
        glPopMatrix()

    
    glColor3f(1, 0, 0)
    for eb in enemy_bullets:
        glPushMatrix()
        glTranslatef(eb[0], eb[1], eb[2])
        glutSolidCube(10)
        glPopMatrix()

    
    glPointSize(4)
    glBegin(GL_POINTS)
    for p in particles:
        glColor3f(p[7] * p[6], p[8] * p[6], p[9] * p[6]) 
        glVertex3f(p[0], p[1], p[2])
    glEnd()
    
    draw_hud()

# Logic

def game_logic():
    global score, player_hp, fuel, game_state, speed, time_tick, level, boss
    global asteroids, monsters, shake_amount, shield_active
    global ship_x, ship_y, ship_z, enemy_bullets, transition_timer
    
    if game_state == "game_over" or game_state == "victory" or game_state == "start":
        return
    
    if game_state == "level_transition": #breather period
        transition_timer += 1
        if transition_timer > 150: 
            game_state = "playing"
            time_tick = 0 
        return 

    time_tick += 0.02
    current_speed = speed + (level * 0.5)
    
    if shake_amount > 0: 
        shake_amount *= 0.9
    
    if game_state == "playing":
        fuel -= 0.02 
        
    if shield_active:
        fuel -= 0.2 
        if fuel <= 0: 
            shield_active = False

    if fuel <= 0 and not shield_active:
        game_state = "game_over"

    threshold = level * 1500
    
    if score >= threshold and not boss["active"]:
        boss["active"] = True
        boss["hp"] = 200 * level 
        boss["max_hp"] = boss["hp"]
        boss["z"] = -2500 
        boss["type"] = level
        asteroids.clear()
        monsters.clear()
        enemy_bullets.clear()
        shake_amount = 20.0 

    # Movement
    for i in range(len(tunnel_rings)):
        tunnel_rings[i] += current_speed * 4
        if tunnel_rings[i] > 100:  #what goes around comes around
            tunnel_rings[i] = -2000
    
    for s in stars:
        s[2] += current_speed * 6
        if s[2] > 50:
            s[2] = -2000
            s[0] = random.randint(-600, 600)
            s[1] = random.randint(-400, 400)

    # Boss Logic
    if boss["active"]:
        boss["z"] += current_speed * 2.5
        
        target_x = ship_x
        move_speed = 2 + (level * 0.2)
        
        if level == 3: 
            target_x += random.randint(-50, 50)
        
        if boss["x"] < target_x - 10: 
            boss["x"] += move_speed
        if boss["x"] > target_x + 10: 
            boss["x"] -= move_speed
        
        shoot_chance = 60 - (level * 5) 
        if random.randint(0, int(shoot_chance)) == 0:
            enemy_bullets.append([boss["x"], boss["y"], boss["z"]])
            if level == 5: 
                enemy_bullets.append([boss["x"]-30, boss["y"], boss["z"]])
                enemy_bullets.append([boss["x"]+30, boss["y"], boss["z"]])

        if abs(boss["z"] - ship_z) < 80:  #boss collision
            if abs(boss["x"] - ship_x) < 80 and abs(boss["y"] - ship_y) < 80:
                if not shield_active:
                    player_hp -= 20 
                    shake_amount = 30.0 
                    spawn_explosion(ship_x, ship_y, ship_z, (1, 0, 0), 20)
                else:
                    score += 50 
                boss["z"] = -2500 
        
        if boss["z"] > 100: 
            boss["z"] = -2500
            
    else:
        spawn_enemies()
        for a in asteroids:
            a[2] += current_speed * 3
            if abs(a[2] - ship_z) < 10 : 
                if abs(a[0] - ship_x) < 50 and abs(a[1] - ship_y) < 50:
                    if not shield_active:
                        player_hp -= 5 
                        shake_amount = 10.0
                        spawn_explosion(a[0], a[1], a[2], (0.5, 0.5, 0.5))
                    a[:] = respawn_obj("asteroid")
            if a[2] > 50: 
                a[:] = respawn_obj("asteroid")

        for m in monsters:
            m[2] += current_speed * 3.5 
            m[0] += math.sin(time_tick * 3 + m[4]) * 5.0
            if abs(m[2] - ship_z) < 50: 
                if abs(m[0] - ship_x) < 50 and abs(m[1] - ship_y) < 50:
                    if not shield_active:
                        player_hp -= 10 
                        shake_amount = 10.0
                        spawn_explosion(m[0], m[1], m[2], (0, 1, 0))
                    m[:] = respawn_obj("monster")
            if m[2] > 50: 
                m[:] = respawn_obj("monster")
            
    for f in powerups:
        f[2] += current_speed * 3
        if abs(f[2] - ship_z) < 50:
            if abs(f[0] - ship_x) < 50 and abs(f[1] - ship_y) < 50:
                fuel = min(100, fuel + 25)
                f[:] = respawn_obj("fuel")
        if f[2] > 50: 
            f[:] = respawn_obj("fuel")

    if player_hp <= 0: 
        game_state = "game_over"

    for b in bullets: 
        b[2] -= 15
    for b in bullets[:]:
        if b[2] < -2000: 
            bullets.remove(b)
            continue
        
        hit = False
        if boss["active"]:
            if abs(b[2] - boss["z"]) < 80 and abs(b[0] - boss["x"]) < 80:
                boss["hp"] -= 10
                spawn_explosion(b[0], b[1], boss["z"], (1, 0.5, 0))
                hit = True
                if boss["hp"] <= 0:
                    boss["active"] = False
                    shake_amount = 10.0 
                    spawn_explosion(boss["x"], boss["y"], boss["z"], (1, 1, 1), 50)
                    enemy_bullets.clear() 
                    
                    if level < max_levels:
                        level += 1
                        player_hp = 100 
                        fuel = 100
                        speed += 0.5
                        game_state = "level_transition" 
                        transition_timer = 0
                    else:
                        game_state = "victory"
        else:
            for a in asteroids:
                if abs(b[2] - a[2]) < 50 and abs(b[0] - a[0]) < 50 and abs(b[1] - a[1]) < 50:
                    spawn_explosion(a[0], a[1], a[2], (0.5, 0.5, 0.5)) 
                    a[:] = respawn_obj("asteroid")
                    score += 10
                    hit = True
                    break
            if not hit:
                for m in monsters:
                    if abs(b[2] - m[2]) < 40 and abs(b[0] - m[0]) < 40:
                        spawn_explosion(m[0], m[1], m[2], (0.2, 1.0, 0.2)) 
                        m[:] = respawn_obj("monster")
                        score += 50
                        hit = True
                        break
        
        if hit and b in bullets: 
            bullets.remove(b)

    for eb in enemy_bullets:
        eb[2] += 10 
        if abs(eb[2] - ship_z) < 20:
            if abs(eb[0] - ship_x) < 25 and abs(eb[1] - ship_y) < 25:
                if not shield_active:
                    player_hp -= 15
                    shake_amount = 15.0
                    spawn_explosion(eb[0], eb[1], eb[2], (1, 0, 0))
                enemy_bullets.remove(eb)
                continue
    
    for eb in enemy_bullets[:]:
        if eb[2] > 100: 
            enemy_bullets.remove(eb)

    for p in particles[:]:
        p[0] += p[3]
        p[1] += p[4]
        p[2] += p[5]
        p[6] -= 0.04
        if p[6] <= 0: 
            particles.remove(p)


# Inputs & Main
def specialKeyListener(key, x, y):
    if key == GLUT_KEY_LEFT: 
        key_state["left"] = True
    if key == GLUT_KEY_RIGHT: 
        key_state["right"] = True
    if key == GLUT_KEY_UP: 
        key_state["up"] = True
    if key == GLUT_KEY_DOWN: 
        key_state["down"] = True

def specialKeyUpListener(key, x, y):
    if key == GLUT_KEY_LEFT: 
        key_state["left"] = False
    if key == GLUT_KEY_RIGHT: 
        key_state["right"] = False
    if key == GLUT_KEY_UP: 
        key_state["up"] = False
    if key == GLUT_KEY_DOWN: 
        key_state["down"] = False





def keyboardListener(key, x, y):
    global bullets, game_state, shield_active, ship_x, ship_y, ship_z, ship_tilt
    
    if key == b' ' and game_state == "start":
        game_state = "playing"
        return
    
    if key == b'w': key_state["w"] = True
    if key == b's': key_state["s"] = True

    if (key == b'r' or key == b'R') and (game_state == "game_over" or game_state == "victory"): 
        init_data()

    if key == b' ' and game_state == "playing":
            rad = math.radians(ship_tilt)
            shift_left = 35 
            shift_forward = 150
            shift_up = 20
    
            gun_z = ship_z + shift_forward
            
            offset_x = 25 * math.cos(rad)
            offset_y = 15 * math.sin(rad)
            
            bullets.append([ (ship_x - shift_left) - offset_x,  (ship_y + shift_up) - offset_y,  ship_z + shift_forward ]) 
            bullets.append([ (ship_x - shift_left) + offset_x,  (ship_y + shift_up) + offset_y,  ship_z + shift_forward ])
            
            spawn_explosion((ship_x - shift_left) - offset_x, (ship_y + shift_up) - offset_y, gun_z, (1, 1, 0.5), 3)
            spawn_explosion((ship_x - shift_left) + offset_x, (ship_y + shift_up) + offset_y, gun_z, (1, 1, 0.5), 3)
    
    if key == b'x': 
        shield_active = True
        
def keyboardUpListener(key, x, y):
    global shield_active
    if key == b'w': 
        key_state["w"] = False
    if key == b's': 
        key_state["s"] = False
    if key == b'x': 
        shield_active = False

def update_input():
    global ship_x, ship_y, ship_z, ship_tilt
    if game_state != "playing": 
        return

    if key_state["left"] and ship_x > -160: 
        ship_x -= ship_speed_lat
        ship_tilt = min(ship_tilt + 3, 35) 
    elif key_state["right"] and ship_x < 160:
        ship_x += ship_speed_lat
        ship_tilt = max(ship_tilt - 3, -35)
    else:
        if ship_tilt > 0: 
            ship_tilt -= 3
        if ship_tilt < 0: 
            ship_tilt += 3

    if key_state["up"] and ship_y < 120: 
        ship_y += ship_speed_lat
    if key_state["down"] and ship_y > -120: 
        ship_y -= ship_speed_lat

    if key_state["w"] and ship_z > -200: 
        ship_z -= ship_speed_z
    if key_state["s"] and ship_z < -20: 
        ship_z += ship_speed_z

def mouseListener(button, state, x, y):
    pass

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    shake_x = random.uniform(-shake_amount, shake_amount)
    shake_y = random.uniform(-shake_amount, shake_amount)
    gluLookAt(0 + shake_x, 0 + shake_y, 300, 0, 0, -100, 0, 1, 0)
    
    if game_state == "playing" or game_state == "level_transition" or game_state == "start":
        
        draw_scene()
        draw_ship()
    
    draw_text_overlay() 
    glutSwapBuffers()

def animate():
    update_input()
    game_logic()
    glutPostRedisplay()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH) 
    glutInitWindowSize(width, height)
    glutInitWindowPosition(100, 100) 
    glutCreateWindow(b"StarWay Survivor")
    
    glEnable(GL_DEPTH_TEST) 
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, width/height, 0.1, 3000)
    glMatrixMode(GL_MODELVIEW)
    
    init_data()
    
    glutDisplayFunc(display)
    glutIdleFunc(animate)
    glutSpecialFunc(specialKeyListener)
    glutSpecialUpFunc(specialKeyUpListener)
    glutKeyboardFunc(keyboardListener)
    glutKeyboardUpFunc(keyboardUpListener) 
    glutMouseFunc(mouseListener)
    
    glutMainLoop()

if __name__ == "__main__":
    main()