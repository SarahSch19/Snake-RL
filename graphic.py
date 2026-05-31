import arcade
from logic import GameLogic, GRID_SIZE, HEAD, BODY, APPLE

TILE_SIZE = 80
MARGIN = 20
HUD_HEIGHT = 50
WINDOW_WIDTH = TILE_SIZE * GRID_SIZE + 2 * MARGIN    # 600
WINDOW_HEIGHT = TILE_SIZE * GRID_SIZE + 2 * MARGIN + HUD_HEIGHT  # 650
ITERATIONS = 10000

# (fps, steps_per_frame, label)
SPEEDS = [
    (2,  1,   "SLOW"),
    (10, 5,   "MEDIUM"),
    (30, 50,  "FAST"),
    (30, 100, "VERY FAST"),
]

COLOR_BG = (20, 20, 20)
COLOR_GRID_BG = (40, 40, 40)
COLOR_EMPTY = (55, 55, 55)
COLOR_HEAD = (0, 210, 80)
COLOR_BODY = (0, 130, 50)
COLOR_APPLE = (220, 50, 50)
COLOR_TEXT = (255, 255, 255)
COLOR_OVERLAY = (0, 0, 0)

CELL_COLORS = {
    None: COLOR_EMPTY,
    HEAD: COLOR_HEAD,
    BODY: COLOR_BODY,
    APPLE: COLOR_APPLE,
}


class Graphic(GameLogic, arcade.Window):
    def __init__(self):
        GameLogic.__init__(self)
        arcade.Window.__init__(self, WINDOW_WIDTH, WINDOW_HEIGHT, "Snake AI")
        self.background_color = COLOR_BG
        self.target_iterations = 0
        self.speed_level = 2  # start at FAST
        self.steps_per_frame = SPEEDS[2][1]
        self.set_update_rate(1 / SPEEDS[2][0])
        self.paused = False

    def run(self, iterations, play_mode):
        self.env.agent.set_play_mode(play_mode)
        self.target_iterations = self.iterations + iterations
        self._apply_speed(0 if play_mode else 2)
        arcade.run()

    def _apply_speed(self, level):
        self.speed_level = level
        fps, steps, _ = SPEEDS[level]
        self.steps_per_frame = steps
        self.set_update_rate(1 / fps)

    def _cell_rect(self, x, y):
        cx = MARGIN + x * TILE_SIZE + TILE_SIZE // 2
        cy = HUD_HEIGHT + MARGIN + (GRID_SIZE - 1 - y) * TILE_SIZE + TILE_SIZE // 2
        return arcade.XYWH(cx, cy, TILE_SIZE - 2, TILE_SIZE - 2)

    def on_draw(self):
        self.clear()

        arcade.draw_rect_filled(
            arcade.LRBT(
                MARGIN,
                WINDOW_WIDTH - MARGIN,
                HUD_HEIGHT + MARGIN,
                WINDOW_HEIGHT - MARGIN,
            ),
            COLOR_GRID_BG,
        )

        for x in range(GRID_SIZE):
            for y in range(GRID_SIZE):
                cell = self.env.grid[x][y]
                color = CELL_COLORS.get(cell, COLOR_EMPTY)
                arcade.draw_rect_filled(self._cell_rect(x, y), color)

        score = self.env.agent.score
        noise = self.env.agent.noise
        mode = f"[{SPEEDS[self.speed_level][2]}]"
        pause = " [PAUSED]" if self.paused else ""
        hud = f"Iter: {self.iterations} / Score: {score} / Noise: {noise:.3f}  {mode}{pause}"
        arcade.draw_text(hud, MARGIN, HUD_HEIGHT // 2, COLOR_TEXT, font_size=14, anchor_y="center")

        if self.iterations >= self.target_iterations:
            arcade.draw_rect_filled(
                arcade.XYWH(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2, 420, 70),
                COLOR_OVERLAY,
            )
            arcade.draw_text(
                "Done — press Q to save and quit",
                WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2,
                COLOR_TEXT, font_size=16,
                anchor_x="center", anchor_y="center",
            )

    def on_update(self, delta_time):
        if self.paused or self.iterations >= self.target_iterations:
            return
        for _ in range(self.steps_per_frame):
            win = self.env.agent.do()
            if win:
                self.update_win()
                self.env.reset()
                self.env.agent.reset()
            if self.iterations >= self.target_iterations:
                break

    def on_key_press(self, key, modifiers):
        if key == arcade.key.Q:
            self.end_game()
            self.close()
        elif key == arcade.key.M:
            self._apply_speed((self.speed_level + 1) % len(SPEEDS))
        elif key == arcade.key.P:
            self.paused = True
        elif key == arcade.key.R:
            self.paused = False


if __name__ == '__main__':
    window = Graphic()
    filename = input("Enter a qtable to load (empty if none): ")
    window.setup(0.8, 0.8, filename)
    play = input("Play mode? (y/n) ") == 'y'
    window.run(ITERATIONS, play)
