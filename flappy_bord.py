from pygame import *
from random import *
init()
#               w    h
window_size = 1200, 800
window = display.set_mode(window_size)
clock = time.Clock()
player_rect = Rect(150, window_size[1] // 2 - 100, 100, 100) 
def generate_tube(count, tube_width = 140, gap = 360, min_height = 50, max_height = 440, distance = 900):
    tubes = [] #pipe list
    start_x = window_size[0] #1200
    for i in range(count):
        height = randint(min_height, max_height)
        top_tube = Rect(start_x, 0, tube_width, height)
        bottom_tube = Rect(start_x, height + gap, tube_width, window_size[1] - (height + gap))
        tubes.extend([top_tube, bottom_tube]) #[]
        start_x += distance
    return tubes
tubes = generate_tube(150)
score = 0
lose = False
y_vel = 2
main_font = font.Font(None, 52)
while 1:
    for e in event.get():
        if e.type == QUIT:
            quit()
    window.fill("light blue")
    draw.rect(window, (255, 0, 0), player_rect) 
    for t in tubes[:]:
        if not lose:
            t.x -= 10
        draw.rect(window, "green", t)
        if t.x <= -100:
            tubes.remove(t)
            score += 0.5
        if player_rect.colliderect(t):
            lose = True
    if len(tubes) < 8:
        tubes += generate_tube(150)
    score_text = main_font.render(f"Score: {int(score)}", True, "black")
    center_x = window_size[0] // 2 - score_text.get_rect().w
    window.blit(score_text, (center_x, 40))
    display.update()
    clock.tick(60)
    keys = key.get_pressed()
    if keys[K_UP] and not lose:
        player_rect.y -= 10
    if keys[K_DOWN] and not lose:
        player_rect.y += 10
    if keys[K_r] and lose:
        lose = False
        score = 0
        tubes = generate_tube(150)
        player_rect.y = window_size[1] // 2 - 100
        y_vel = 2
    if player_rect.y >= window_size[1] - player_rect.h:
        lose = True
    if lose:
        player_rect.y += y_vel
        y_vel *= 1.1