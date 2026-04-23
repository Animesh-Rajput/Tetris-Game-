import pygame
import random

# Initialize pygame
pygame.init()

# Colors
colors = [
    (0, 0, 0),
    (0, 255, 0),
    (255, 0, 0),
    (0, 255, 255),
    (255, 255, 0),
    (255, 165, 0),
    (0, 0, 255),
    (128, 0, 128)
]

# Block shapes
shapes = [
    [[1, 1, 1, 1]],
    [[1, 1], [1, 1]],
    [[0, 1, 0], [1, 1, 1]],
    [[1, 0, 0], [1, 1, 1]],
    [[0, 0, 1], [1, 1, 1]],
    [[1, 1, 0], [0, 1, 1]],
    [[0, 1, 1], [1, 1, 0]]
]

# ---------------- BLOCK CLASS ----------------
class Block:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.type = random.randint(0, len(shapes) - 1)
        self.shape = shapes[self.type]
        self.color = random.randint(1, len(colors) - 1)
        self.rotation = 0

    def rotate(self):
        self.shape = list(zip(*self.shape[::-1]))

# ---------------- TETRIS CLASS ----------------
class Tetris:
    def __init__(self, height, width):
        self.height = height
        self.width = width
        self.field = [[0 for _ in range(width)] for _ in range(height)]
        self.score = 0
        self.state = "start"
        self.block = None

    def new_block(self):
        self.block = Block(3, 0)

    def intersects(self):
        for i, row in enumerate(self.block.shape):
            for j, val in enumerate(row):
                if val:
                    x = self.block.x + j
                    y = self.block.y + i
                    if x < 0 or x >= self.width or y >= self.height:
                        return True
                    if y >= 0 and self.field[y][x]:
                        return True
        return False

    def freeze(self):
        for i, row in enumerate(self.block.shape):
            for j, val in enumerate(row):
                if val:
                    self.field[self.block.y + i][self.block.x + j] = self.block.color

        self.break_lines()
        self.new_block()

        if self.intersects():
            self.state = "gameover"

    def break_lines(self):
        lines = 0
        for i in range(self.height):
            if 0 not in self.field[i]:
                del self.field[i]
                self.field.insert(0, [0 for _ in range(self.width)])
                lines += 1

        self.score += lines ** 2

    def move_down(self):
        self.block.y += 1
        if self.intersects():
            self.block.y -= 1
            self.freeze()

    def move_side(self, dx):
        self.block.x += dx
        if self.intersects():
            self.block.x -= dx

    def rotate(self):
        old_shape = self.block.shape
        self.block.rotate()
        if self.intersects():
            self.block.shape = old_shape

# ---------------- MAIN GAME ----------------
screen = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Tetris")

clock = pygame.time.Clock()
game = Tetris(20, 10)

counter = 0
speed = 30

running = True
while running:
    if game.block is None:
        game.new_block()

    counter += 1
    if counter > speed:
        counter = 0
        game.move_down()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                game.move_side(-1)
            if event.key == pygame.K_RIGHT:
                game.move_side(1)
            if event.key == pygame.K_DOWN:
                game.move_down()
            if event.key == pygame.K_UP:
                game.rotate()
            if event.key == pygame.K_SPACE:
                while not game.intersects():
                    game.block.y += 1
                game.block.y -= 1
                game.freeze()
            if event.key == pygame.K_ESCAPE:
                game = Tetris(20, 10)

    screen.fill((0, 0, 0))

    # Draw grid
    for i in range(game.height):
        for j in range(game.width):
            pygame.draw.rect(screen, (50, 50, 50),
                             [j * 20, i * 20, 20, 20], 1)
            if game.field[i][j]:
                pygame.draw.rect(screen, colors[game.field[i][j]],
                                 [j * 20, i * 20, 20, 20])

    # Draw current block
    for i, row in enumerate(game.block.shape):
        for j, val in enumerate(row):
            if val:
                pygame.draw.rect(screen, colors[game.block.color],
                                 [(game.block.x + j) * 20,
                                  (game.block.y + i) * 20,
                                  20, 20])

    # Display score
    font = pygame.font.SysFont("Arial", 20)
    text = font.render(f"Score: {game.score}", True, (255, 255, 255))
    screen.blit(text, (220, 20))

    # Game Over
    if game.state == "gameover":
        font = pygame.font.SysFont("Arial", 30)
        text = font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(text, (100, 250))

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
