from time import sleep

from logic import GameLogic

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

    def setup(self):
        super().setup()

    def run(self):
        while self.iterations < 10000:
            if self.iterations > 9990:
                self.print_grid()
                print(self.env.get_radar())
                print()
                sleep(0.5)
            win = self.env.agent.do()
            if win:
                self.update_win()
                self.env.reset()
                self.env.agent.reset()
        print(self.scores)


if __name__ == '__main__':
    window = NoGraphic()
    window.setup()
    window.run()
    # window.print_grid()
