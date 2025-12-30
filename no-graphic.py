from time import sleep
from logic import GameLogic

ITERATIONS = 10000

class NoGraphic(GameLogic):
    def __init__(self):
        super().__init__()
        self.levels = 0

    def print_grid(self):
        for line in self.env.grid:
            print('|', end="")
            for col in line:
                if col is None:
                    print(' ', end="|")
                else:
                    print(col, end='|')
            print()

    def run(self, iterations, play_mode):
        self.env.agent.set_play_mode = play_mode
        print(self.env.agent.play_mode)
        sleep(1)
        while self.iterations < iterations:
            # print(f"{self.iterations} / {self.env.get_status()}")
            # if self.iterations > 9990:
            #     self.print_grid()
            #     print(self.env.get_status())
            #     print()
            #     sleep(0.5)
            # print(self.iterations)
            win = self.env.agent.do()
            if win:
                self.update_win()
                self.env.reset()
                self.env.agent.reset()
        self.print_grid()
        print(self.scores)
        self.end_game()


if __name__ == '__main__':
    window = NoGraphic()
    filename = input("Enter a qtable to load (empty if none) : ")
    run_again = ''
    iterations = ITERATIONS
    window.setup(0.8, 0.8, filename)
    while run_again == '':
        play = input("Play mode ? (y/n)") == 'y'
        # print(play_mode)
        # sleep(1)
        print("Running")
        window.run(iterations, play)
        iterations += ITERATIONS
        run_again = input("Enter to run again, any other to quit ")

    # window.print_grid()
