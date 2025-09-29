from pico2d import *
import random

class Grass:
    # 생성자함수 초기화수행
    def __init__(self):
        # grass 객체의 속성을 정의하고 초기화
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400, 30)
        pass

    def update(self):
        pass


# Game object class here


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False



open_canvas()

class Boy:
    def __init__(self):
        self.image = load_image('run_animation.png')
        self.x = random.randint(50, 400)
        self.frame = random.randint(0,7)
    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, 90)
    pass

    def update(self):
        self.x += 5
        self.frame = (self.frame + 1) % 8
        pass

class Big_Ball:
    def __init__(self):
        self.image = load_image('ball41x41.png')
        self.x, self.y = random.randint(50, 750), 599
        self.fall_speed = random.randint(1, 10)

    def draw(self):
        self.image.draw(self.x, self.y)
        pass

    def update(self):

        if self.y > 65:
            self.y -= self.fall_speed
        else:
            self.y = 65
        pass

class Small_Ball:
    def __init__(self):
        self.image = load_image('ball21x21.png')
        self.x, self.y = random.randint(50, 750), 599
        self.fall_speed = random.randint(1, 10)

    def draw(self):
        self.image.draw(self.x, self.y)
        pass

    def update(self):
        if self.y > 55:
            self.y -= self.fall_speed
        else:
            self.y = 55
        pass


def reset_world():
    global running
    global world # world list - 모든 객체들을 가지고 있는 리스트

    world = [] # 하나도 객체가 없는 월드
    running = True

    # 땅을 만들고 월드에 추가
    grass = Grass()
    world.append(grass)

    # 소년 11명을 만들고 월드에 추가
    team = [Boy() for _ in range(11)]
    world += team

    # 크기가 다른 두 공 총 20개를 만들고 월드에 추가
    count = random.randint(1, 20)
    big_balls = [Big_Ball() for _ in range(count)]
    small_balls = [Small_Ball() for _ in range(20 - count)]
    world += big_balls
    world += small_balls

    pass


# 게임 로직
def update_world():
   for game_object in world:
        game_object.update()
   pass


def render_world():
    # 월드에 객체들을 그린다.
    clear_canvas()
    for game_object in world:
         game_object.draw()
    update_canvas()
    pass


reset_world()


while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)
close_canvas()
