import random

class WhackAMole:
    def __init__(self, size):
        self.size = size
        self.score = 0
        self.mole_pos = 0

    def spawn_mole(self):
        self.mole_pos = random.randint(1, self.size)

    