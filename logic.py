from random import random, choice
from math import floor
# from matplotlib import pyplot as plt


GRID_SIZE = 7
RADAR_SIZE = 9
CENTER = (3,3)
UP, DOWN, LEFT, RIGHT = (0,-1), (0,1), (-1,0), (1,0)
MOVES = [UP, DOWN, LEFT, RIGHT]
HEAD, BODY, APPLE, WALL = 'O', 'X', 'A', 'W'

REWARD_WIN = 100
REWARD_HIT = -10
REWARD_MOVE = -2

LEARNING_RATE = 0.8
DISCOUNT_FACTOR = 0.8
NOISE = 1

def sign(value):
    if value < 0:
        return -1
    elif value == 0:
        return 0
    else:
        return 1

def radar_index(x, y): # thanks Alex
    return 3*x+y+4

def is_in_grid(c):
    return 0 <= c < GRID_SIZE

def arg_max(table):
    return max(table, key=table.get)

class EnvironmentLogic:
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
        self.agent = AgentLogic(self)
        self.snake_body = [self.agent.head]
        self.update_snake()
        self.apple = self.set_apple()

    def reset(self):
        self.apple = self.set_apple()

    def update_snake(self):
        x = self.agent.head[0]
        y = self.agent.head[1]
        self.grid[x][y] = HEAD
        for c in self.agent.body:
            self.grid[c[0]][c[1]] = BODY

    def clear_square(self, coordinates):
        self.grid[coordinates[0]][coordinates[1]] = None

    def get_radar(self):
        radar = [None] * RADAR_SIZE
        x = self.agent.head[0]
        y = self.agent.head[1]
        for j in range(-1, 2):
            for i in range(-1, 2):
                if i != 0 or j != 0:
                    if is_in_grid(x + i):
                        if is_in_grid(y + j):
                            radar[radar_index(i, j)] = self.grid[x+i][y+j]
                        else:
                            radar[radar_index(i, j)] = WALL
                    else:
                        radar[radar_index(i, j)] = WALL
        if not radar.__contains__(APPLE):
            x_diff = sign(self.apple[0] - x)
            y_diff = sign(self.apple[1] - y)
            radar[radar_index(x_diff,y_diff)] = APPLE
        return tuple(radar)

    def eat_apple(self):
        return self.apple == self.agent.head

    def is_valid_move(self, coordinates):
        is_grid = is_in_grid(coordinates[0]) and is_in_grid(coordinates[1])
        is_hit_self = self.agent.body.__contains__(coordinates)
        return is_grid and not is_hit_self

    def do(self, move):
        prev_position = self.agent.head
        new_x = self.agent.head[0] + move[0]
        new_y = self.agent.head[1] + move[1]
        if self.is_valid_move((new_x, new_y)):
            self.clear_square(prev_position)
            self.agent.move(new_x, new_y)
            self.update_snake()
            if self.eat_apple():
                return REWARD_WIN, self.get_radar()
            return REWARD_MOVE, self.get_radar()
        return REWARD_HIT, self.get_radar()


class QTableLogic:
    def __init__(self):
        self.qtable = {}
        self.learning_rate = LEARNING_RATE
        self.discount_factor = DISCOUNT_FACTOR

    def add_state(self, state):
        if state not in self.qtable.keys():
            self.qtable[state] = {}
            for a in MOVES:
                self.qtable[state][a] = 0.0

    def get_state(self, state):
        return self.qtable[state]

    def update(self, reward, prev_state, new_state, current_action):
        self.add_state(prev_state)
        self.add_state(new_state)
        max_q = max(self.qtable[new_state].values())
        self.qtable[prev_state][current_action] += self.learning_rate * (reward + self.discount_factor * max_q - self.qtable[prev_state][current_action])

    def print(self):
        print('------QTABLE------')
        for state, actions in self.qtable.items():
            positives_actions = dict([(a, p) for (a, p) in actions.items() if p > 0.0])
            if len(positives_actions) != 0:
                print(state, end=': ')
                max_action = max(positives_actions, key=positives_actions.get)
                print(f'{max_action}: {actions[max_action]}', end=', ')
                print('')
        print('----------------')


class AgentLogic:
    def __init__(self, environment):
        self.noise = NOISE
        self.env = environment
        self.head = CENTER
        self.score = 0
        self.current_action = None
        self.qtable = QTableLogic()
        self.prev_state = None
        self.state = None
        self.size = 0
        self.body = []
        self.last_tail_position = None

    def reset(self):
        self.score = 0

    def gain_body(self):
        self.body.append(self.last_tail_position)
        self.size += 1
        self.env.update_snake()

    def die(self):
        for coordinates in self.body:
            self.env.clear_square(coordinates)
        self.env.clear_square(self.head)
        self.size = 0
        self.body = []
        self.head = CENTER
        self.env.update_snake()

    def choose_action(self):
        if random() < self.noise:
            self.noise *= 0.9999
            return choice(MOVES)
        self.qtable.add_state(self.state)
        return arg_max(self.qtable.get_state(self.state))

    def move(self, x, y):
        if self.size == 0:
            self.last_tail_position = self.head
        else:
            self.last_tail_position = self.body.pop()
            self.env.clear_square(self.last_tail_position)
            self.body.insert(0, self.head)
        self.head = (x, y)

    def do(self):
        self.state = self.env.get_radar()
        action = self.choose_action()

        reward, new_state = self.env.do(action)
        self.score += reward

        if reward == REWARD_WIN:
            self.gain_body()

        if reward == REWARD_HIT:
            self.die()

        self.qtable.update(reward, self.state, new_state, action)
        self.prev_state = self.state
        self.state = new_state

        return self.env.eat_apple()

class GameLogic:
    def __init__(self):
        self.env = None
        self.iterations = 0
        self.scores = []

    def setup(self):
        self.env = EnvironmentLogic()
        self.env.setup()

    def update_win(self):
        self.iterations += 1
        self.scores.append(self.env.agent.score)

    # def end_game(self):
    #     plt.figure(1)
    #     plt.plot(self.ryu_score, label="Ryu")
