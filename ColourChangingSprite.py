#Write a program that detects when keys are pressed and changes the color of a sprite when it touches the screen boundaries.

#Starting
import pygame as py
#Function
def TheGame():
    py.init()
    ScreenWidth,ScreenHeight=800,500
    ScreenSize= (ScreenWidth,ScreenHeight)
    Screen = py.display.set_mode(ScreenSize)
    py.display.set_caption('Hollow and Solid Ball')
    Screen.fill((255,255,255))
    #Colours
    colours={'rouge':py.Color('red'),
             'jaune':py.Color('yellow'),
             'bleu':py.Color('blue'),
             'gris':py.Color('grey'),
             'noir':py.Color('black')
             }
    SpriteColour=py.Color('orange')
    x,y=40,30
    SpriteWidth,SpriteHeight=100,(100/2)
    clock=py.time.Clock()
    #While Loop
    running=True
    while running:
        for event in py.event.get():
            if event.type==py.QUIT:
                py.quit()
        pressed=py.key.get_pressed()
        if pressed[py.K_LEFT]:x-=3
        if pressed[py.K_UP]:y-=3
        if pressed[py.K_RIGHT]:x+=3
        if pressed[py.K_DOWN]:y+=3
        x=min(max(0,x),ScreenWidth-SpriteWidth)
        y=min(max(0,y),ScreenHeight-SpriteHeight)
        #Colour Changing when touchhing borders
        if x==0:current_colour=colours['bleu']
        elif x==ScreenWidth-SpriteWidth:current_colour=colours['rouge']
        elif y==0:current_colour=colours['gris']
        elif y==ScreenHeight-SpriteHeight:current_colour=colours['jaune']
        else:current_colour=colours['noir']
        py.draw.rect(Screen,SpriteColour,(x,y,SpriteWidth,SpriteHeight))
        py.display.flip()
        clock.tick(10*60)
    py.quit()
if __name__=='__main__':
    TheGame()