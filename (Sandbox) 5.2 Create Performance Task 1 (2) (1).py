

import random
app.background = gradient('midnightBlue', 'navy', 'black',start='bottom')

# I create a main character which able to move left and right. 

pilot=Group(
Oval(200,360,10,30,fill='yellow'),
Oval(200,360,10,30,fill='yellow',rotateAngle=90)
)
bullets=Group()
villains=Group()

button=Group(
    Circle(360,360,20,fill='red'),
    Label('Shoot',360,360)
    )
gameOver=Label("Game Over", 200, 200, size=60,fill='white')
gameOver.visible=False

score=Label(0,380,20,size=20,fill='white')


# the vilians are bascially falling down and trying to hit the main charecter if they main charecter game over. 


app.stepsperSecond=30
app.counter=0
def onMakevillains(x,y):
    app.counter+=1
    for villain in villains.children:
        villain.centerY+=villain.dy
        if(bullets.hitsShape(villains)==True):
            villains.remove(villain)
            score.value+=1 
        if(villains.hitsShape(pilot)==True):
            gameOver.visible=True
            app.paused=True
    if(app.counter==25):
        villain=Star(x,y,20,20,fill='saddleBrown')
        villain.dy=random.randint(5,10)
        villains.add(villain)
        app.counter=0
    

# this is for the main charecter to shot at the valling falling down 

def onMakebullet(mouseX,mouseY):
    if(button.hits(mouseX,mouseY)==True):
        bullet =Circle(pilot.centerX,pilot.centerY,5,fill='red')
        bullets.add(bullet)
        bullet.centerY-=20
    for bullet in bullets.children:
        bullet.centerY-=20
        if(bullet.centerY<=0):
           bullets.remove(bullet)
    
  
def onMousePress(mouseX,mouseY):
    onMakebullet(mouseX,mouseY)
    



def onStep():
    x=random.randint(0,400)
    y=random.randint(0,100)
    onMakebullet(0,0)
    onMakevillains(x,y) 
    
        
def onKeyPress(key):
    
    if(key =='right'):
        pilot.centerX +=30
    if (key =='left'):
        pilot.centerX -=30         

    
        
