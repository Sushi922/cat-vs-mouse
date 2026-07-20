import pgzrun
from random import randint
WIDTH=500
HEIGHT=500
TITLE="Cat vs mouse"

score=0
gameover=False

cat=Actor("cat")
cat.pos=250,250

mouse=Actor("mouse")
mouse.pos=150,150

def draw():
    screen.blit("background",(0,0))
    cat.draw()
    mouse.draw()
    screen.draw.text("score:"+str(score),color="pink",topleft=(10,24))

    if gameover:
        screen.fill("pink")
        screen.draw.text("Times up and your final score is"+str(score),
                         fontsize=30, pos=(100,100) ,color="black"
        
        )
def place_cat():
    cat.x=randint(50,450)
    cat.y=randint(50,450)

def update():
    global score
    if keyboard.left:
        mouse.x-=2

    if keyboard.right:
        mouse.x+=2

    if keyboard.up:
        mouse.y-=2

    if keyboard.down:
        mouse.y+=2

    chase=mouse.colliderect(cat)
    if chase:
        score=score+10
        place_cat()

def time_up():
    global gameover
    gameover=True
clock.schedule(time_up,10.0)


pgzrun.go()
