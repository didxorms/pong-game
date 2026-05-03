import tkinter as tk


WIDTH = 800
HEIGHT = 500
PADDLE_WIDTH = 14
PADDLE_HEIGHT = 90
BALL_SIZE = 16
PADDLE_SPEED = 8
WINNING_SCORE = 7


class PongGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Ping Pong")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            self.root,
            width=WIDTH,
            height=HEIGHT,
            bg="#101820",
            highlightthickness=0,
        )
        self.canvas.pack()

        self.keys = set()
        self.left_score = 0
        self.right_score = 0
        self.running = True

        self.left_paddle = self.canvas.create_rectangle(
            30,
            HEIGHT // 2 - PADDLE_HEIGHT // 2,
            30 + PADDLE_WIDTH,
            HEIGHT // 2 + PADDLE_HEIGHT // 2,
            fill="#f2f7ff",
            outline="",
        )
        self.right_paddle = self.canvas.create_rectangle(
            WIDTH - 30 - PADDLE_WIDTH,
            HEIGHT // 2 - PADDLE_HEIGHT // 2,
            WIDTH - 30,
            HEIGHT // 2 + PADDLE_HEIGHT // 2,
            fill="#f2f7ff",
            outline="",
        )
        self.ball = self.canvas.create_oval(0, 0, BALL_SIZE, BALL_SIZE, fill="#ffcf56", outline="")

        self.score_text = self.canvas.create_text(
            WIDTH // 2,
            42,
            text="0 : 0",
            fill="#f2f7ff",
            font=("Arial", 28, "bold"),
        )
        self.message_text = self.canvas.create_text(
            WIDTH // 2,
            HEIGHT - 35,
            text="왼쪽: W/S   오른쪽: ↑/↓   다시 시작: Space",
            fill="#94a3b8",
            font=("Arial", 13),
        )

        self.draw_center_line()
        self.reset_ball(direction=1)

        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<KeyRelease>", self.on_key_release)

    def draw_center_line(self):
        for y in range(0, HEIGHT, 28):
            self.canvas.create_rectangle(
                WIDTH // 2 - 2,
                y + 8,
                WIDTH // 2 + 2,
                y + 20,
                fill="#314155",
                outline="",
            )

    def on_key_press(self, event):
        key = event.keysym.lower()
        self.keys.add(key)

        if key == "space" and not self.running:
            self.left_score = 0
            self.right_score = 0
            self.running = True
            self.canvas.itemconfig(self.message_text, text="왼쪽: W/S   오른쪽: ↑/↓   다시 시작: Space")
            self.update_score()
            self.reset_ball(direction=1)

    def on_key_release(self, event):
        self.keys.discard(event.keysym.lower())

    def move_paddle(self, paddle, dy):
        x1, y1, x2, y2 = self.canvas.coords(paddle)
        if y1 + dy < 0:
            dy = -y1
        elif y2 + dy > HEIGHT:
            dy = HEIGHT - y2
        self.canvas.move(paddle, 0, dy)

    def move_paddles(self):
        if "w" in self.keys:
            self.move_paddle(self.left_paddle, -PADDLE_SPEED)
        if "s" in self.keys:
            self.move_paddle(self.left_paddle, PADDLE_SPEED)
        if "up" in self.keys:
            self.move_paddle(self.right_paddle, -PADDLE_SPEED)
        if "down" in self.keys:
            self.move_paddle(self.right_paddle, PADDLE_SPEED)

    def reset_ball(self, direction):
        self.canvas.coords(
            self.ball,
            WIDTH // 2 - BALL_SIZE // 2,
            HEIGHT // 2 - BALL_SIZE // 2,
            WIDTH // 2 + BALL_SIZE // 2,
            HEIGHT // 2 + BALL_SIZE // 2,
        )
        self.ball_dx = 5 * direction
        self.ball_dy = 3

    def update_score(self):
        self.canvas.itemconfig(self.score_text, text=f"{self.left_score} : {self.right_score}")

    def check_winner(self):
        if self.left_score >= WINNING_SCORE:
            self.running = False
            self.canvas.itemconfig(self.message_text, text="왼쪽 플레이어 승리! Space를 눌러 다시 시작")
        elif self.right_score >= WINNING_SCORE:
            self.running = False
            self.canvas.itemconfig(self.message_text, text="오른쪽 플레이어 승리! Space를 눌러 다시 시작")

    def move_ball(self):
        self.canvas.move(self.ball, self.ball_dx, self.ball_dy)
        ball = self.canvas.coords(self.ball)
        left = self.canvas.coords(self.left_paddle)
        right = self.canvas.coords(self.right_paddle)

        if ball[1] <= 0 or ball[3] >= HEIGHT:
            self.ball_dy *= -1

        if self.overlaps(ball, left) and self.ball_dx < 0:
            self.ball_dx *= -1.08
            self.ball_dy += self.hit_offset(ball, left) * 0.18

        if self.overlaps(ball, right) and self.ball_dx > 0:
            self.ball_dx *= -1.08
            self.ball_dy += self.hit_offset(ball, right) * 0.18

        if ball[2] < 0:
            self.right_score += 1
            self.update_score()
            self.check_winner()
            self.reset_ball(direction=-1)
        elif ball[0] > WIDTH:
            self.left_score += 1
            self.update_score()
            self.check_winner()
            self.reset_ball(direction=1)

    def overlaps(self, a, b):
        return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]

    def hit_offset(self, ball, paddle):
        ball_center = (ball[1] + ball[3]) / 2
        paddle_center = (paddle[1] + paddle[3]) / 2
        return ball_center - paddle_center

    def game_loop(self):
        self.move_paddles()
        if self.running:
            self.move_ball()
        self.root.after(16, self.game_loop)

    def run(self):
        self.game_loop()
        self.root.mainloop()


if __name__ == "__main__":
    PongGame().run()
