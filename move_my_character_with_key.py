from pico2d import *

open_canvas()
ground = load_image('TUK_GROUND.png')
animation = load_image('animation_sheet.png')

frame_cols = 8
frame_rows = 4
frame_w = animation.w // frame_cols
frame_h = animation.h // frame_rows

x,y = 400,300
running = True
dir_x, dir_y = 0,0
frame = 0
last_dir = 1

def handle_events():
    global running, dir_x, dir_y
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                running = False
            elif event.key == SDLK_RIGHT:
                dir_x += 1
            elif event.key == SDLK_LEFT:
                dir_x -= 1
            elif event.key == SDLK_UP:
                dir_y += 1
            elif event.key == SDLK_DOWN:
                dir_y -= 1
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir_x -= 1
            elif event.key == SDLK_LEFT:
                dir_x += 1
            elif event.key == SDLK_UP:
                dir_y -= 1
            elif event.key == SDLK_DOWN:
                dir_y += 1

while running:

    clear_canvas()
    ground.draw(400,300)
    if dir_x > 0:
        row = 1
    elif dir_x < 0:
        row = 0
    elif dir_y != 0:
        row = 1 if last_dir == 1 else 0
    else:
        row = 3 if last_dir == 1 else 2
    animation.clip_draw(frame_w * frame, frame_h * row, frame_w, frame_h, x, y)
    update_canvas()
    handle_events()
    x += dir_x * 5
    y += dir_y * 5

    half_w, half_h = frame_w // 2, frame_h // 2
    if x < half_w:
        x = half_w
    if x > 800 - half_w:
        x = 800 - half_w
    if y < half_h:
        y = half_h
    if y > 600 - half_h:
        y = 600 - half_h

    frame = (frame + 1) % 8

    delay(0.05)

close_canvas()