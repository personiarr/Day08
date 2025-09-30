from pico2d import *
import random


# Game object class here
class Grass:
    def __init__(self):
        self.image = load_image('grass.png')
    def draw(self):
        self.image.draw(400, 30)
    def update(self): # interaction
        pass

class Boy:
    def __init__(self):
        self.image = load_image('character.png')
        self.run_image = load_image('run_animation.png')
        self.locate = random.randint(0,300)
        self.run_frame = random.randint(0,7) * 4
        self.run_speed = random.randint(1,3)
    def draw(self):
        self.run_image.clip_draw(self.run_frame//4 * 100, 0, 100, 100, self.locate, 90)

    def update(self):
        self.locate += self.run_speed
        self.run_frame = (self.run_frame + 1) % 32

class Zombie:
    def __init__(self):
        self.image = load_image('zombie_run_animation.png')
        self.frame = 0
        self.x,self.y = 100,170
    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame*frame_width, 0, frame_width, frame_height, self.x, self.y, frame_width //2, frame_height //2)
    def update(self):
        self.frame = (self.frame + 1) % 10
        self.x += 5

class Ball:
    def __init__(self):
        self.ball_type = random.randint(0,1)#0:small. 1:big

        if self.ball_type==0:
            self.image=load_image('ball21x21.png')
        else:
            self.image = load_image('ball41x41.png')
        self.x=random.randint(0,800)
        self.y=599
        self.speed = random.randint(3,20)
    def draw(self):
        self.image.draw(self.x,self.y)
    def update(self):
        ball_height = self.image.h
        if self.ball_type==1:
            if self.y==30+ball_height:
                return
            elif self.y < 30+ball_height:
                self.y = 30+ball_height
            else:
                self.y-=self.speed
        else :
            if self.y==40+ball_height:
                return
            elif self.y <40+ball_height:
                self.y = 40+ball_height
            else:
                self.y-=self.speed



def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False


def reset_world():
    global running
    running = True

    global world # 모든 게임객체 담는 리스트
    world = []

    grass = Grass()
    world.append(grass)

    ball=[Ball() for _ in range(20)]
    world+=ball

    zombie = Zombie()
    world.append(zombie)
    
    team = [Boy() for _ in range(11)]
    world+=team



def update_world():
    for game_object in world:
        game_object.update()
def render_world():
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()



open_canvas()
reset_world()

running = True
while running:
    handle_events()
    update_world()
    render_world()
    delay(0.01)


close_canvas()
