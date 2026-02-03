import pyxel

# Position et physique du joueur
x = 40
y = 60
vy = 0           # vitesse verticale
on_ground = True # est-ce qu'il est au sol ?

def update():
    global x, y, vy, on_ground

    # touche saut
    if pyxel.btnp(pyxel.KEY_SPACE) and on_ground:
        vy = -5           # impulsion vers le haut
        on_ground = False

    # appliquer la gravité
    vy += 0.5
    y += vy

    # collision avec le sol (par ex. y = 60)
    if y >= 60:
        y = 60
        vy = 0
        on_ground = True

def draw():
    pyxel.cls(0)
    pyxel.rect(x, y, 8, 8, 11)  # petit carré comme joueur

pyxel.init(160, 120)
pyxel.run(update, draw)