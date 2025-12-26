import random

class WhackAMole:
    def __init__(self, size):
        self.size = size
        self.score = 0
        self.mole_pos = 0

    def spawn_mole(self):
        self.mole_pos = random.randint(1, self.size)

    def display(self):
        print("\n" + "=" * 20)
        for i in range(1, self.size + 1):
            if i == self.mole_pos:
                print("★", end=" ")
            else:
                print("O", end=" ")
        print(f"\n현재 점수: {self.score}")

    def whack(self, player_input):
        if player_input == self.mole_pos:
            print("잡았다!")
            self.score += 10
            return True
        else:
            print("놓쳤다!")
            return False

game = WhackAMole(5)
while True:
    game.spawn_mole()
    game.display()

    user_choice = int(input("몇번 때릴까요? (숫자 입력): "))
    game.whack(user_choice)

    if input("그만할까요? (y/n): ") == 'y':
        break

print(f"최종점수: {game.score}점!")