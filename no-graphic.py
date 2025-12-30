from logic import Game

class NoGraphic(Game):
    def __init__(self):
        super().__init__()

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


if __name__ == '__main__':
    window = NoGraphic()
    window.setup()
    window.print_grid()
