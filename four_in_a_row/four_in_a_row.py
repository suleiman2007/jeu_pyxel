import pyxel, time

class Jeu:
    def __init__(self):
        pyxel.init(228, 128, title='puissance de 4')
        pyxel.mouse(True)

        self.game = True
        self.tour = True
        self.first_line = [1, 0, 0, 0, 0, 0, 0]
        self.first_line_pos = 0
        self.web = [[0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0]]

        pyxel.load('images.pyxres')

        pyxel.run(self.update, self.draw)

    def deplacer(self):
        if pyxel.btnp(pyxel.KEY_RIGHT) and not(self.first_line[-1]):
            self.first_line[self.first_line_pos] -= [-1, 1][self.tour]
            self.first_line_pos += 1
            self.first_line[self.first_line_pos] += [-1, 1][self.tour]
        if pyxel.btnp(pyxel.KEY_LEFT) and not(self.first_line[0]):
            self.first_line[self.first_line_pos] -= [-1, 1][self.tour]
            self.first_line_pos -= 1
            self.first_line[self.first_line_pos] += [-1, 1][self.tour]

    def placer(self):
        if pyxel.btnp(pyxel.KEY_DOWN):
            if self.web[0][self.first_line_pos]:
                pass
            else:
                self.first_line = [0, 0, 0, 0, 0, 0, 0]
                i = 0
                while i < 6 and self.web[i][self.first_line_pos] == 0:
                    i += 1
                if i == 6:
                    self.web[i-1][self.first_line_pos] += [-1, 1][self.tour]
                else:
                    self.web[i-1][self.first_line_pos] += [-1, 1][self.tour]

                self.game = self.gagne(i-1, self.first_line_pos)
                self.tour = not self.tour
                self.first_line = [[-1, 1][self.tour], 0, 0, 0, 0, 0, 0]
                self.first_line_pos = 0

    def ligne(self, i, j):
        count = 1
        for k in range(1, 4):
            if j+k <= 6 and self.web[i][j+k] == self.web[i][j]:
                count += 1
            else:
                break
        for k in range(1, 4):
            if j-k >= 0 and self.web[i][j-k] == self.web[i][j]:
                count += 1
            else:
                break
        if count == 4:
            return True
        return False
    
    def diagonale_rigth(self, i, j):
        count = 1
        for k in range(1, 4):
            if j+k <= 6 and i+k <= 5 and self.web[i+k][j+k] == self.web[i][j]:
                count += 1
            else:
                break
        for k in range(1, 4):
            if j-k >= 0 and i-k >= 0 and self.web[i-k][j-k] == self.web[i][j]:
                count += 1
            else:
                break
        if count == 4:
            return True
        return False 
    
    def diagonale_left(self, i, j):
        count = 1
        for k in range(1, 4):
            if j-k >= 0 and i+k <= 5 and self.web[i+k][j-k] == self.web[i][j]:
                count += 1
            else:
                break
        for k in range(1, 4):
            if j+k <= 6 and i-k >= 0 and self.web[i-k][j+k] == self.web[i][j]:
                count += 1
            else:
                break
        if count == 4:
            return True
        return False
    
    def cologne(self, i, j):
        count = 1
        for k in range(1,4):
            if i+k <= 5 and i >= 2 and self.web[i+k][j] == self.web[i][j]:
                count += 1
            else:
                break
        if count == 4:
            return True
        return False

    def gagne(self, i, j):
        if self.ligne(i, j):
            return False
        elif self.diagonale_rigth(i, j):
            return False
        elif self.diagonale_left(i, j):
            return False
        elif self.cologne(i, j):
            return False
        return True


    def update(self):
        self.deplacer()

        self.placer()

    def draw(self):
        pyxel.cls(0)

        if self.game:
            for k in range(7):
                pyxel.blt(20+16*k, 4, 0, [0, 16, 32][self.first_line[k]], 16, 16, 16)

            for i in range(6):
                for j in range(7):
                    pyxel.blt(20+16*j, 20+16*i, 0, [0, 16, 32][self.web[i][j]], 0, 16, 16)

            pyxel.blt(218, 4, 0, 0, 64, 8, 8)
            pyxel.blt(208, 4, 0, 8, 64, 8, 8)
            pyxel.text(170, 5, 'Deplacer', 7)
            pyxel.blt(218, 16, 0, 0, 72, 8, 8)
            pyxel.text(190, 18, 'Lacher', 7)

        else:
            if not self.tour == 1:
                pyxel.blt(50, 64, 0, 0, 32, 8, 16)
                pyxel.blt(60, 64, 0, 8, 32, 8, 16)
                pyxel.blt(70, 64, 0, 16, 32, 8, 16)
                pyxel.blt(82, 64, 0, 24, 32, 16, 16)
                pyxel.blt(100, 64, 0, 40, 32, 8, 16)
                pyxel.blt(110, 64, 0, 48, 32, 8, 16)
            else:
                pyxel.blt(50, 64, 0, 0, 48, 8, 16)
                pyxel.blt(60, 64, 0, 8, 48, 8, 16)
                pyxel.blt(70, 64, 0, 16, 48, 8, 16)
                pyxel.blt(80, 64, 0, 24, 48, 8, 16)
                pyxel.blt(92, 64, 0, 32, 48, 16, 16)
                pyxel.blt(110, 64, 0, 48, 48, 8, 16)
                pyxel.blt(120, 64, 0, 56, 48, 8, 16)
            #pyxel.text(50,64, f'{['RED', 'BLUE'][0 if not self.tour == 1 else 1]} WIN', 7)

Jeu()


