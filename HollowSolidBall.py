#Write a program to create a Pygame window with two circles, one solid and another hollow circle with border width 3. Keep the background colour as - white RGB(255, 255, 255) and the colour of the rectangle as green (0, 255, 0). Try changing the values of centre and radius to see how the position and size of the balls change

#Starting
import pygame as py
py.init()
ScreenSize= (500*2,700)
Screen = py.display.set_mode(ScreenSize)
py.display.set_caption('Hollow and Solid Ball')
Screen.fill((255,255,255))
BLUE=(0,0,255)
py.draw.circle(Screen,BLUE,(100,100),50)
py.draw.circle(Screen,BLUE,(50,50),10,2)

#While Loop

running=True
while running:
    for event in py.event.get():
        if event.type==py.QUIT:
            py.quit()
    py.display.flip()