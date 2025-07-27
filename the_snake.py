import pygame
import random

# Инициализация pygame
pygame.init()

# Размеры экрана и сетки
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Цвета
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BORDER_COLOR = (93, 216, 228)
BOARD_BACKGROUND_COLOR = BLACK

# Глобальные переменные
screen: pygame.Surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock: pygame.time.Clock = pygame.time.Clock()

# Направления
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class GameObject:
    """Базовый класс игрового объекта."""

    def __init__(self, position=(0, 0), body_color=BLACK):
        """Инициализация игрового объекта."""
        self.position = position
        self.body_color = body_color

    def draw(self, surface):
        """Отрисовка объекта на поверхности."""
        rect = pygame.Rect(
            self.position[0] * GRID_SIZE,
            self.position[1] * GRID_SIZE,
            GRID_SIZE,
            GRID_SIZE
        )
        pygame.draw.rect(surface, self.body_color, rect)
        pygame.draw.rect(surface, BORDER_COLOR, rect, 1)


class Apple(GameObject):
    """Класс яблока, которое ест змейка."""

    def __init__(self):
        """Создание яблока в случайной позиции."""
        super().__init__()
        self.body_color = RED
        self.randomize_position()

    def randomize_position(self):
        """Выбор новой случайной позиции для яблока."""
        self.position = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1)
        )


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self):
        """Инициализация змейки."""
        super().__init__(position=(5, 5), body_color=GREEN)
        self.positions = [self.position]
        self.direction = RIGHT

    def get_head_position(self):
        """Возвращает позицию головы змейки."""
        return self.positions[0]

    def move(self):
        """Двигает змейку в текущем направлении."""
        head_x, head_y = self.get_head_position()
        dir_x, dir_y = self.direction
        new_x = (head_x + dir_x) % GRID_WIDTH
        new_y = (head_y + dir_y) % GRID_HEIGHT
        new_head = (new_x, new_y)

        if new_head in self.positions:
            raise SystemExit("Game over")

        self.positions = [new_head] + self.positions[:-1]
        self.position = new_head

    def grow(self):
        """Увеличивает длину змейки на одну клетку."""
        self.positions.append(self.positions[-1])

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        self.positions = [(5, 5)]
        self.direction = RIGHT
        self.position = (5, 5)

    def update_direction(self, new_direction):
        """Обновляет направление движения, избегая разворота назад."""
        if (new_direction[0] != -self.direction[0]
                or new_direction[1] != -self.direction[1]):
            self.direction = new_direction

    def draw(self, surface):
        """Отрисовка всех сегментов змейки."""
        for pos in self.positions:
            rect = pygame.Rect(
                pos[0] * GRID_SIZE,
                pos[1] * GRID_SIZE,
                GRID_SIZE,
                GRID_SIZE
            )
            pygame.draw.rect(surface, self.body_color, rect)
            pygame.draw.rect(surface, BORDER_COLOR, rect, 1)


def handle_keys(snake):
    """Обработка нажатий клавиш."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                snake.update_direction(UP)
            elif event.key == pygame.K_s:
                snake.update_direction(DOWN)
            elif event.key == pygame.K_a:
                snake.update_direction(LEFT)
            elif event.key == pygame.K_d:
                snake.update_direction(RIGHT)


def main():
    """Основной цикл игры."""
    pygame.display.set_caption("Змейка")

    snake = Snake()
    apple = Apple()

    while True:
        clock.tick(10)
        handle_keys(snake)
        snake.move()

        if snake.get_head_position() == apple.position:
            snake.grow()
            apple.randomize_position()

        screen.fill(BOARD_BACKGROUND_COLOR)
        snake.draw(screen)
        apple.draw(screen)
        pygame.display.update()


if __name__ == '__main__':
    main()
