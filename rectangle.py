#Write a program to create a Pygame window with a rectangle in it. Keep the background colour as - black RGB(0,0,0) and color of the rectangle as blue (0, 125, 255). Position the rectangle anywhere on the screen. Try changing the values of top, left, height and width to see how the position and size of the rectangle changes.

#Starting
import pygame as py
py.init()
ScreenSize= (500,500)
Screen = py.display.set_mode(ScreenSize)
py.display.set_caption('Rectangle')

#While Loop

running=True
while running:
    for event in py.event.get():
        if event.type==py.QUIT:
            py.quit()
    py.draw.rect(Screen,(255,0,0),py.Rect(0,0,80,60),0)
    py.display.flip()