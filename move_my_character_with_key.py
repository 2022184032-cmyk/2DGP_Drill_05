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
character = load_image('character.png')

for x in range(0, 800, 5):

    clear_canvas()
    ground.draw(400,300)
    character.draw(400,300)
    update_canvas()
    delay(0.05)

close_canvas()