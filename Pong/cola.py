from PPlay.window import *
from PPlay.gameimage import *

from PPlay.sprite import *

window = Window(1000,600)
window.set_title('Pong')
scenario = GameImage("bg.jpg")

ball = Sprite("ball.png")
ball.x = window.width/2 - ball.width/2
ball.y = window.height/2 - ball.height/2
velX = 0.9
velY = 0.9

rightBar = Sprite("bar.jpg")
rightBar.x = window.width - 4 * rightBar.width
rightBar.y = window.height/2 - rightBar.height/2
player = 0

leftBar = Sprite("bar.jpg")
leftBar.x = 3 * leftBar.width
leftBar.y = window.height/2 - leftBar.height/2
ia = 0

keyboard = Window.get_keyboard()

play = False

while True:

    if ball.x < 0 or ball.x > window.width - ball.width:
        if ball.x < 0:
            player += 1
        else:
            ia += 1
        ball.x = window.width / 2 - ball.width / 2
        ball.y = window.height / 2 - ball.height / 2
        rightBar.x = window.width - 4 * rightBar.width
        rightBar.y = window.height / 2 - rightBar.height / 2
        leftBar.x = 3 * leftBar.width
        leftBar.y = window.height / 2 - leftBar.height / 2
        velX = 0.9
        velY = 0.9
        play = False

    if keyboard.key_pressed("space"):
        play = True

    if play:
        #Colisão nas paredes horizontais
        if ball.y < 0 or ball.y > window.height-ball.height:
            velY *= -1

        #Movimentação do player
        if keyboard.key_pressed("up") and (rightBar.y > 0):
            rightBar.y -= 0.9
        if keyboard.key_pressed("down") and (rightBar.y < window.height - rightBar.height):
            rightBar.y += 0.9

        #Movimentação da IA
        if velY > 0 and leftBar.y < window.height-leftBar.height:
            leftBar.y += 0.9
        if velY < 0 and leftBar.y > 0:
            leftBar.y -= 0.9

        #Colisão com os pads
        if ball.collided(leftBar) or ball.collided(rightBar):
            velX *= -1.06
            velY *= 1.06

        ball.x += velX
        ball.y += velY

    scenario.draw()
    rightBar.draw()
    leftBar.draw()
    window.draw_text(str(ia), window.width/2-85, 10, size=60, color=(255, 255, 255), font_name="Arial", bold=True, italic=False)
    window.draw_text(str(player), window.width/2+50, 10, size=60, color=(255, 255, 255), font_name="Arial", bold=True, italic=False)
    ball.draw()
    window.update()