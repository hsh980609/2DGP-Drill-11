import random
from pico2d import *

import game_framework
import game_world

from boy import Boy
from grass import Grass
from ball import Ball
from zombie import Zombie

boy = None


def handle_events():
    event_list = get_events()
    for event in event_list:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            boy.handle_event(event)

def init():
    global boy

    grass = Grass()
    game_world.add_object(grass, 0)
    game_world.add_collision_pair('grass:ball', grass, None)

    boy = Boy()
    game_world.add_object(boy, 1)

    global balls
    balls = [Ball(random.randint(100, 1600-100),60,0) for i in range(10)]
    game_world.add_objects(balls, 1)

    zombies = [Zombie() for i in range(4)]
    game_world.add_objects(zombies, 1)

    # 소년과 볼 사이에 충돌검사가 필요하다는 정보 추가.
    game_world.add_collision_pair('boy:ball',boy,None)
    game_world.add_collision_pair('boy:zombie', boy, None)

    for ball in balls:
        game_world.add_collision_pair('boy:ball',None,ball)
        game_world.add_collision_pair(('zombie:ball'),None,ball)

    # 좀비랑 볼에 대한 충돌검사 필요
    for zombie in zombies:
        game_world.add_collision_pair('zombie:ball',zombie,None)
        game_world.add_collision_pair('boy:zombie',None,zombie)



def update():
    game_world.update()
    # for ball in balls.copy(): # 리스트 안에서 직접적으로 지우는것보다는 복사하여 지우는게 좋음.
    #     if game_world.collide(boy, ball):
    #         print('COLLISION boy : ball')
    #         boy.ball_count += 1
    #         game_world.remove_object(ball) # 게임월드에서 볼을 지워주면
    #         balls.remove(ball) # balls 안의 해당 ball도 삭제해줘야 함
    game_world.handle_collisions()


def draw():
    clear_canvas()
    game_world.render()
    update_canvas()


def finish():
    game_world.clear()

def pause(): pass
def resume(): pass

