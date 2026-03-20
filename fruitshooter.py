import pgzrun
import random

WIDTH = 800
HEIGHT = 800

basket = Actor("basket")

enemies = []
object  = Actor(random.choice(["fruit","bomb"]))

basket.pos = (WIDTH//2,HEIGHT-60)
speed = 10
object.x = random.randint(70,WIDTH-70)
object.y = -100 
enemies.append(object)
score = 0

def display_Score():
    screen.draw.text("SCORE ="+str(score),(500,30))
    

def update():
    global score
    if keyboard.a:
        basket.x-= speed 
        if basket.x <= 0:
            basket.x = 0
    elif keyboard.d:
        basket.x+= speed
        if basket.x >= WIDTH:
            basket.x = WIDTH
    
    for j in enemies:
        j.y+=5 
        if j.colliderect(basket):
                sounds.eep.play()
                if j.image == "bomb":
                    score -=50 
                else:
                    score+=100
                j.y = -100
                j.x = random.randint(50,WIDTH-50)
                j.image = random.choice(["fruit","bomb"])
         
        if j.y > HEIGHT:
            j.y = -100
            j.x = random.randint(50,WIDTH-50)
            j.image = random.choice(["fruit","bomb"])

def draw():
    screen.clear()
    screen.fill("darkblue")
    
    for j in enemies:
        j.draw()
    basket.draw()
    display_Score()

pgzrun.go()

                





        






