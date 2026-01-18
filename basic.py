import pgzrun
import random
WIDTH=700
HEIGHT=400

basket=Actor("basket2")
basket.pos=(WIDTH//2,HEIGHT-50)

fruit=Actor("apple")
fruit.pos=(random.randint(50,WIDTH-50),0)

score=0
lives=3
speed=3

def draw():
    screen.clear()
    screen.blit("bg",(0,0))
    basket.draw()
    fruit.draw()
    screen.draw.text(f"SCORE: {score}",(10,10),fontsize=20, color="black")
    screen.draw.text(f"LIVES: {lives}",(10,30),fontsize=20, color="black")
    if lives==0:
        screen.blit("bg 2",(0,0))
        screen.draw.text(f"SCORE: {score}",(300,350),fontsize=30,color="white")

def update():
    global score, lives, speed 
    if keyboard.left and basket.x>50:
        basket.x-=5
    if keyboard.right and basket.x<950:
        basket.x+=5
    fruit.y+=speed
    if fruit.colliderect(basket):
        score+=1
        fruit.pos=(random.randint(50,WIDTH-50),0)
    if fruit.y>HEIGHT:
        lives-=1
        fruit.pos=(random.randint(50,WIDTH-50),0)
pgzrun.go()