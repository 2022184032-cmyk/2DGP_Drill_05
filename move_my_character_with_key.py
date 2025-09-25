#상하좌우 방향키이를 이용해서 캐릭터를 상하좌우로 이동.
#IDLE 애니메이션 있어야 함.
#배경 : TUK_GROUND.png 사용
#화면 경계면에 다다르면 더 이상 진행하지 않음.
#소스코드 이름은 move_my_character_with_key.py

#주의사항  : 깃커밋로그 충분히, 적절하게 진행해야함. (그렇지 않을 경우 0점)
#채점기준: 상하좌우 이동 (1점)
#              IDLE 애니메이션 (1점)

#            화면경계면 벗어나지 않음 (1점)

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
    animation.clip_draw(frame_w * 0, frame_h * 0, frame_w, frame_h, x, y)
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

    delay(0.05)

close_canvas()