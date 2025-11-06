"""
bomberman.py
Clone retrô do clássico Bomberman em Python + Pygame.
Autor: HigorGLdS

Funcionalidades:
- Mapa baseado em grid (blocos, paredes e destrutíveis)
- Colocação e explosão de bombas
- Destruição de blocos e inimigos
- Power-ups (+velocidade, +alcance, +bombas)
- Pontuação e vidas
- Sons (bomba, explosão, power-up)

Execução:
1) pip install pygame
2) python music_generator.py
3) python bomberman.py
"""

import pygame
import sys
import os
import random

# =============== CONFIGURAÇÕES GERAIS ===============
TILE = 32
COLS, ROWS = 15, 13
WIDTH, HEIGHT = COLS * TILE, ROWS * TILE
FPS = 60

ASSETS_SONS = "sons"

# CORES
BG = (20, 20, 40)
WALL = (70, 70, 140)
BLOCK = (180, 100, 50)
PLAYER_COL = (255, 255, 0)
ENEMY_COL = (255, 0, 0)
EXPLOSION_COL = (255, 180, 0)

# =============== INICIALIZAÇÃO ===============
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bomberman Retro - Higor")
clock = pygame.time.Clock()
FONT = pygame.font.SysFont("consolas", 22)


def load_sound(name):
    try:
        return pygame.mixer.Sound(os.path.join(ASSETS_SONS, name))
    except:
        return None


SND_BOMB = load_sound("bomb.wav")
SND_EXPLOSION = load_sound("explosion.wav")
SND_POWER = load_sound("power.wav")

# =============== MAPA (0 = chão, 1 = parede fixa, 2 = bloco destruível) ===============
MAP = []
for r in range(ROWS):
    row = []
    for c in range(COLS):
        if r == 0 or c == 0 or r == ROWS - 1 or c == COLS - 1:
            row.append(1)
        elif r % 2 == 0 and c % 2 == 0:
            row.append(1)
        elif random.random() < 0.3 and not (r < 3 and c < 3):
            row.append(2)
        else:
            row.append(0)
    MAP.append(row)


# =============== CLASSES ===============
class Player:
    def __init__(self):
        self.col, self.row = 1, 1
        self.x, self.y = self.col * TILE, self.row * TILE
        self.speed = 3
        self.bomb_range = 2
        self.max_bombs = 1
        self.active_bombs = 0
        self.score = 0
        self.lives = 3

    def move(self, dx, dy):
        new_col = self.col + dx
        new_row = self.row + dy
        if MAP[new_row][new_col] == 0:
            self.col, self.row = new_col, new_row
            self.x, self.y = self.col * TILE, self.row * TILE

    def place_bomb(self, bombs):
        if self.active_bombs < self.max_bombs:
            if not any(b.col == self.col and b.row == self.row for b in bombs):
                bombs.append(Bomb(self.col, self.row, self.bomb_range))
                self.active_bombs += 1
                if SND_BOMB:
                    SND_BOMB.play()

    def draw(self, surf):
        pygame.draw.rect(surf, PLAYER_COL, (self.x + 4, self.y + 4, TILE - 8, TILE - 8))


class Bomb:
    def __init__(self, col, row, bomb_range):
        self.col, self.row = col, row
        self.timer = FPS * 2
        self.range = bomb_range

    def update(self):
        self.timer -= 1
        return self.timer <= 0

    def draw(self, surf):
        pygame.draw.circle(
            surf, (50, 50, 50),
            (self.col * TILE + TILE // 2, self.row * TILE + TILE // 2),
            TILE // 3
        )


class Explosion:
    def __init__(self, col, row, bomb_range):
        self.positions = [(col, row)]
        for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            for i in range(1, bomb_range + 1):
                nc, nr = col + d[0] * i, row + d[1] * i
                if MAP[nr][nc] == 1:
                    break
                self.positions.append((nc, nr))
                if MAP[nr][nc] == 2:
                    MAP[nr][nc] = 0
                    break
        self.timer = FPS * 0.4
        if SND_EXPLOSION:
            SND_EXPLOSION.play()

    def update(self):
        self.timer -= 1
        return self.timer <= 0

    def draw(self, surf):
        for (c, r) in self.positions:
            pygame.draw.rect(surf, EXPLOSION_COL, (c * TILE, r * TILE, TILE, TILE))


class Enemy:
    def __init__(self):
        self.col = random.randint(5, COLS - 2)
        self.row = random.randint(5, ROWS - 2)
        self.x, self.y = self.col * TILE, self.row * TILE
        self.dir = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        self.timer = 0
        self.alive = True

    def update(self):
        if not self.alive:
            return
        self.timer -= 1
        if self.timer <= 0:
            self.timer = random.randint(10, 30)
            self.dir = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        nc = self.col + self.dir[0]
        nr = self.row + self.dir[1]
        if MAP[nr][nc] == 0:
            self.col, self.row = nc, nr
            self.x, self.y = self.col * TILE, self.row * TILE

    def draw(self, surf):
        if self.alive:
            pygame.draw.rect(surf, ENEMY_COL, (self.x + 6, self.y + 6, TILE - 12, TILE - 12))


class PowerUp:
    def __init__(self, col, row, kind):
        self.col, self.row = col, row
        self.kind = kind

    def apply(self, player: Player):
        if self.kind == "speed":
            player.speed += 1
        elif self.kind == "range":
            player.bomb_range += 1
        elif self.kind == "bomb":
            player.max_bombs += 1
        if SND_POWER:
            SND_POWER.play()

    def draw(self, surf):
        color = {"speed": (0, 255, 255), "range": (255, 255, 255), "bomb": (255, 100, 255)}[self.kind]
        pygame.draw.circle(surf, color, (self.col * TILE + TILE // 2, self.row * TILE + TILE // 2), TILE // 4)


# =============== FUNÇÕES DE DESENHO ===============
def draw_map(surf):
    for r in range(ROWS):
        for c in range(COLS):
            if MAP[r][c] == 1:
                pygame.draw.rect(surf, WALL, (c * TILE, r * TILE, TILE, TILE))
            elif MAP[r][c] == 2:
                pygame.draw.rect(surf, BLOCK, (c * TILE + 2, r * TILE + 2, TILE - 4, TILE - 4))


def draw_hud(surf, player):
    text = FONT.render(f"Score: {player.score}  Lives: {player.lives}", True, (255, 255, 255))
    surf.blit(text, (10, HEIGHT - 28))


# =============== LOOP PRINCIPAL ===============
def main():
    player = Player()
    enemies = [Enemy() for _ in range(4)]
    bombs = []
    explosions = []
    powerups = []

    running = True
    while running:
        clock.tick(FPS)
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if e.key == pygame.K_SPACE:
                    player.place_bomb(bombs)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player.move(0, -1)
        elif keys[pygame.K_s]:
            player.move(0, 1)
        elif keys[pygame.K_a]:
            player.move(-1, 0)
        elif keys[pygame.K_d]:
            player.move(1, 0)

        # Atualiza bombas e explosões
        for b in bombs[:]:
            if b.update():
                explosions.append(Explosion(b.col, b.row, b.range))
                bombs.remove(b)
                player.active_bombs -= 1

        for ex in explosions[:]:
            if ex.update():
                explosions.remove(ex)
            else:
                for (c, r) in ex.positions:
                    # Mata inimigos
                    for en in enemies:
                        if en.col == c and en.row == r and en.alive:
                            en.alive = False
                            player.score += 100
                    # Mata player
                    if player.col == c and player.row == r:
                        player.lives -= 1
                        player.col, player.row = 1, 1
                        player.x, player.y = TILE, TILE

                    # Chance de gerar power-up
                    if random.random() < 0.05:
                        kind = random.choice(["speed", "range", "bomb"])
                        powerups.append(PowerUp(c, r, kind))

        for en in enemies:
            en.update()

        # Coleta power-ups
        for p in powerups[:]:
            if p.col == player.col and p.row == player.row:
                p.apply(player)
                powerups.remove(p)

        # Redesenha tela
        screen.fill(BG)
        draw_map(screen)
        for b in bombs:
            b.draw(screen)
        for ex in explosions:
            ex.draw(screen)
        for en in enemies:
            en.draw(screen)
        for p in powerups:
            p.draw(screen)
        player.draw(screen)
        draw_hud(screen, player)

        pygame.display.flip()

        # Game over
        if player.lives <= 0:
            pygame.quit()
            sys.exit()


if __name__ == "__main__":
    main()