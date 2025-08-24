from PPlay.window import *
from PPlay.gameimage import *
from PPlay.sprite import *
import random

janela = Window(900, 600)
janela.set_title("PongBol")
cenario = GameImage("campo (1).jpg")
bola = GameImage("bolaa.png")
gol1 = Sprite("goleiro (5).png")
gol2 = GameImage("goleiro (4).png")

gol1.x= -50
gol1.y = janela.height/2 - gol1.height

gol2.x= janela.width - 200
gol2.y = janela.height/2 - gol2.height

bola.x = janela.width/2 - bola.width/2
bola.y = janela.height/2 - bola.height/2

velx = 0.5
vely = 0.5

vegx = 0.6
vegy = 0.7

ale= random.randint(0,1)
ato= random.randint(2,3)
while True:
    gol1.move_key_y(0.6)

    if ale==1:
        bola.x += velx
    elif ale==0:
        bola.x -= velx
    if ato==2:
        bola.y += vely
    elif ato==3:
        bola.y -= vely

    if (bola.y<0 or bola.y>546):
        vely = -vely

    gol2.y += vegy
    if (gol2.y<0 or gol2.y>380):
        vegy = -vegy

    if bola.collided(gol1):
        velx = velx * -1.1
    if bola.collided(gol2):
        velx = velx * -1.1

    cenario.draw()
    gol1.draw()
    gol2.draw()
    bola.draw()
    janela.update()

if bola.x > janela.width / 2:
    while gol2.y != janela.height / 2:
        if gol2.y < janela.height / 2:
            gol2.y += 2
        if gol2.y > janela.height / 2:
            gol2.y -= 2

            if ato == 2:
                bola.y += vely
                if bola.x <= janela.width / 2:
                    if vely < 0 and gol2.y > 0:
                        gol2.y -= 2
                    if vely > 0 and gol2.y < janela.height - gol2.height:
                        gol2.y += 2

            elif ato == 3:
                bola.y -= vely
                if bola.x <= janela.width / 2:
                    if vely > 0 and gol2.y > 0:
                        gol2.y -= 2
                    if vely < 0 and gol2.y < janela.height - gol2.height:
                        gol2.y += 2