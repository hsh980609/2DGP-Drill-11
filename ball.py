from pico2d import *
import game_world
import game_framework

PIXEL_PER_METER = (1.0 / 0.03)  # 1pixel = 3cm, 1m = 33.33 pixel
GRAVITY = 9.8  # 중력 가속도 (m/s²)

class Ball:
    image = None

    def __init__(self, x = 400, y = 300, throwin_speed = 15, throwin_angle = 45):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y = x, y
        self.xv = throwin_speed * math.cos(math.radians(throwin_angle))  # m/s
        self.yv = abs(throwin_speed * math.sin(math.radians(throwin_angle)))   # m/s
        self.stopped = True if throwin_speed == 0.0 else False

    def draw(self):
        self.image.draw(self.x, self.y)
        draw_rectangle(*self.get_bb()) # 넘겨주는 값은 튜플이라 하나의 인자로 받아들이기 때문에 *로 언팩킹.-> 4개의 인자가 됌.

    def update(self):
        if self.stopped:
            return
        # 위치 업데이트
        self.x += self.xv * game_framework.frame_time * PIXEL_PER_METER
        self.y += self.yv * game_framework.frame_time * PIXEL_PER_METER

        # y 축 속도에 중력 가속도 적용
        self.yv -= GRAVITY * game_framework.frame_time  # m/s

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

    def handle_collision(self, group, other):
        if group == 'boy:ball':
            game_world.remove_object(self)
        elif group == 'grass:ball':
            self.stopped = True
        # 좀비랑 부딪히면 삭제
        elif group == 'zombie:ball':
            if not self.stopped:
                print(f"날아오는 볼:좀비 충돌")
                game_world.remove_object(self)
            else:
                # print(f"바닥에 볼:좀비 충돌")
                pass



