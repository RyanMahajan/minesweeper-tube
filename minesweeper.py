import pygame
import random

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

mine_count = 50
grid_size = (16, 9)
grid = {}
reveal = set()
cell_size = min(screen.get_width() // grid_size[0], screen.get_height() // grid_size[1])

grid_select = (grid_size[0] // 2, grid_size[1] // 2)
start = True

MINE = 1
SAFE = 0

font = pygame.font.Font(None, 36)

for col in range(grid_size[0]):
    for row in range(grid_size[1]):
        grid[(col, row)] = SAFE

for i in range(mine_count):
    x = random.randint(0,grid_size[0])
    y = random.randint(0,grid_size[1])
    grid[(x,y)] = MINE

def minesweep(pos):
    if not ((0 <= pos[0] < grid_size[0]) and (0 <= pos[1] < grid_size[1])):
        return -1
    elif grid[pos] == MINE:
        return MINE
    elif grid[pos] == SAFE:
        reveal.add(pos)
        if minecount(pos) == 0:
            if not (pos[0],pos[1]+1) in reveal:
                minesweep((pos[0], pos[1]+1))
            if not (pos[0]-1,pos[1]) in reveal:
                minesweep((pos[0]-1, pos[1]))
            if not (pos[0]+1,pos[1]) in reveal:
                minesweep((pos[0]+1, pos[1]))
            if not (pos[0],pos[1]-1) in reveal:
                minesweep((pos[0], pos[1]-1))
        return SAFE

def minecount(pos):
    count = 0
    if (pos[0]-1,pos[1]+1) in grid.keys():
        count += grid[(pos[0]-1, pos[1]+1)]
    if (pos[0],pos[1]+1) in grid.keys():
        count += grid[(pos[0], pos[1]+1)]
    if (pos[0]+1,pos[1]+1) in grid.keys():
        count += grid[(pos[0]+1, pos[1]+1)]
    if (pos[0]-1,pos[1]) in grid.keys():
        count += grid[(pos[0]-1, pos[1])]
    if (pos[0]+1,pos[1]) in grid.keys():
        count += grid[(pos[0]+1, pos[1])]
    if (pos[0]-1,pos[1]-1) in grid.keys():
        count += grid[(pos[0]-1, pos[1]-1)]
    if (pos[0],pos[1]-1) in grid.keys():
        count += grid[(pos[0], pos[1]-1)]
    if (pos[0]+1,pos[1]-1) in grid.keys():
        count += grid[(pos[0]+1, pos[1]-1)]
    return count

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("purple")  

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        grid_select = (grid_select[0],grid_select[1]-1)
    if keys[pygame.K_a]:
        grid_select = (grid_select[0]-1,grid_select[1])
    if keys[pygame.K_s]:
        grid_select = (grid_select[0],grid_select[1]+1)
    if keys[pygame.K_d]:
        grid_select = (grid_select[0]+1,grid_select[1])
    if keys[pygame.K_RETURN]:
        if start:
            grid[(grid_select[0]-1,grid_select[1]+1)] = SAFE
            grid[(grid_select[0],grid_select[1]+1)] = SAFE
            grid[(grid_select[0]+1,grid_select[1]+1)] = SAFE
            grid[(grid_select[0]-1,grid_select[1])] = SAFE
            grid[(grid_select[0],grid_select[1])] = SAFE
            grid[(grid_select[0]+1,grid_select[1])] = SAFE
            grid[(grid_select[0]-1,grid_select[1]-1)] = SAFE
            grid[(grid_select[0],grid_select[1]-1)] = SAFE
            grid[(grid_select[0]+1,grid_select[1]-1)] = SAFE
            start = False
        if minesweep(grid_select) == MINE:
            pygame.quit()

    for (col, row), state in grid.items():
        r = pygame.Rect(col * cell_size, row * cell_size, cell_size, cell_size)

        if (col, row) in reveal: 
            pygame.draw.rect(screen, "purple", r)
            pygame.draw.rect(screen, "black", r, width = 1)
            label = font.render(f"{minecount((col, row))}", True, (0,0,0))
            label_rect = label.get_rect(center=r.center)
            screen.blit(label, label_rect)

        else:
            pygame.draw.rect(screen, "green", r)
            pygame.draw.rect(screen, "black", r, width = 1)

        if (col, row) == grid_select:
            pygame.draw.rect(screen, "black", r, width = 3)
        

    pygame.display.flip()
    clock.tick(10)

pygame.quit()

