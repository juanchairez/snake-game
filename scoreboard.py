from turtle import Turtle

ALINGMENT = 'center'
FONT = ('Trebuchet MS', 18, 'bold')

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = -1
        with open(file = 'data.txt', mode = 'r') as highscore:
            self.high_score = int(highscore.read())
        self.color('OliveDrab4')
        self.penup()
        self.ht()
        self.display_highscore()

    def display(self):
        self.score += 1
        self.clear()
        self.write(f"Score:    {self.score}", False, ALINGMENT, FONT)
        if self.score > self.high_score:
            with open(file='data.txt', mode='w') as highscore:
                highscore.write(str(self.score))
            self.high_score = self.score
        self.display_highscore()

    def display_highscore(self):
        self.teleport(-190, 290)
        self.write(f"High Score:    {self.high_score}", False, ALINGMENT, FONT)
        self.teleport(200, 290)

    def reset(self):
        self.score = -1
        self.display()

    # def game_over(self):
    #     self.teleport(0, 0)
    #     self.write("GAME OVER", False, ALINGMENT, FONT)