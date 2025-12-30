from random import random
from math import floor

GRID_SIZE = 7
CENTER = (3,3)
UP, DOWN, LEFT, RIGHT, LEFT_UP, RIGHT_UP, LEFT_DOWN, RIGHT_DOWN = (0,-1), (0,1), (-1,0), (0,1), (-1,-1), (1,-1), (-1,1), (1,1)
MOVES = [UP, DOWN, LEFT, RIGHT, LEFT_UP, RIGHT_UP, LEFT_DOWN, RIGHT_DOWN]
HEAD = 'O'
BODY = 'X'
APPLE = 'A'
WALL = 'W'

def sign(value):
    if value < 0:
        return -1
    elif value == 0:
        return 0
    else:
        return 1

def radar_index(x, y):
    return 3*x+y+4

class LogicEnvironment:
    def __init__(self):
        self.apple = None
        self.agent = None
        self.grid = [None] * GRID_SIZE
        self.snake_body = None
        for i in range(GRID_SIZE):
            self.grid[i] = [None] * GRID_SIZE

    def set_apple(self):
        x = floor(random() * 10 % GRID_SIZE)
        y = floor(random() * 10 % GRID_SIZE)
        if (x, y) == self.agent.head:
            return self.set_apple() # recurse :)
        self.grid[x][y] = APPLE
        return x,y

    def setup(self):
        self.agent = LogicAgent(self)
        self.snake_body = [self.agent.head]
        self.move_head()
        self.apple = self.set_apple()

    def move_head(self):
        x = self.agent.head[0]
        y = self.agent.head[1]
        self.grid[x][y] = HEAD

    def get_radar(self):
        radar = [None] * 9
        x = self.agent.head[0]
        y = self.agent.head[1]
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i != 0 or j != 0:
                    if x + i >= 0:
                        if y + j >= 0:
                            radar[radar_index(i, j)] = self.grid[x+i][y+j]
                        else:
                            radar[radar_index(i, j)] = WALL
                    else:
                        radar[radar_index(i, j)] = WALL
        if radar.__contains__(APPLE): # not sure it works
            return radar
        # todo compute apple position
        x_diff = sign(self.apple[0] - x)
        y_diff = sign(self.apple[1] - y)
        radar[radar_index(x_diff,y_diff)] = APPLE
        return radar


class LogicAgent:
    def __init__(self, environment):
        self.env = environment
        self.head = CENTER

    def move(self, move):
        self.head = (self.head[0] + move[0], self.head[1] + move[1])

class Game:
    def __init__(self):
        self.env = None

    def setup(self):
        self.env = LogicEnvironment()
        self.env.setup()
        print(self.env.get_radar())