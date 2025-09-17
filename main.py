import pygame, random

pygame.init()
size = 20
width, height = 20, 20
win = pygame.display.set_mode((width*size, height*size))
clock = pygame.time.Clock()

snake = [(10,10)]
move = (1,0)
food = (10,10)
score = 0

def new_food():
    while True:
        f = (random.randint(0, width-1), random.randint(0, height-1))
        if f not in snake:
            return f

run = True
game_over = False

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key in [pygame.K_UP, pygame.K_w]: move = (0,-1)
            if event.key in [pygame.K_DOWN, pygame.K_s]: move = (0,1)
            if event.key in [pygame.K_LEFT, pygame.K_a]: move = (-1,0)
            if event.key in [pygame.K_RIGHT, pygame.K_d]: move = (1,0)

    if not game_over:
        head = (snake[0][0]+move[0], snake[0][1]+move[1])
        if head in snake or not (0<=head[0]<width and 0<=head[1]<height):
            game_over = True
        else:
            snake.insert(0, head)
            if head == food:
                score += 1
                food = new_food()
            else:
                snake.pop()

        win.fill((0,0,0))
        for x,y in snake:
            pygame.draw.rect(win, (0,255,0), (x*size, y*size, size, size))
        pygame.draw.rect(win, (255,0,0), (food[0]*size, food[1]*size, size, size))
        pygame.display.set_caption(f"Score: {score}")
        pygame.display.flip()
        clock.tick(10)
    else:
        win.fill((0,0,0))
        font = pygame.font.SysFont(None, 40)
        text = font.render(f"Game Over! Score: {score}", True, (255,255,255))
        win.blit(text, (width*size//2-text.get_width()//2, height*size//2-text.get_height()//2))
        pygame.display.flip()
        pygame.time.wait(2000)
        # Start again!
        snake = [(5,5)]
        move = (1,0)
        food = new_food()
        score = 0
        game_over = False

pygame.quit()