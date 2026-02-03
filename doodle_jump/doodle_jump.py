import pyxel

class Jeu:
    def __init__(self):
        self.game = True
        self.pos_doodle = [45, 136]
        
        self.vy = 0   # vitesse verticale
        self.en_decente = True
        self.plats = [[40, 147]]

        pyxel.init(96, 152, "Double jump")
        pyxel.load("images.pyxres")
        pyxel.run(self.update, self.draw)

    def saut(self):
        # Déclenchement du saut
        for plats in self.plats:
            if -6 < self.pos_doodle[0] - plats[0] < 18 and plats[1] - self.pos_doodle[1] == 11 and self.en_decente:
                self.vy = -5  # impulsion vers le haut
                en_decente = False
        

        # Gravité
        self.vy += 0.3
        self.pos_doodle[1] += self.vy

        if self.vy == 0:
            en_decente = True

        # Collision avec le sol
        if self.pos_doodle[1] >= 136:
            self.pos_doodle[1] = 136
            self.vy = 0

    def deplacements(self):
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.pos_doodle[0] += 1.25
        if pyxel.btn(pyxel.KEY_LEFT):
            self.pos_doodle[0] += -1.25    

    def update(self):
        self.saut()
        
        self.deplacements()

    def draw(self):
        if self.game:
            pyxel.cls(0)
            for plats in self.plats:
                pyxel.blt(plats[0], plats[1], 0, 8, 0, 19, 4)
            pyxel.blt(self.pos_doodle[0], self.pos_doodle[1], 0, 0, 0, 7, 11)

Jeu()