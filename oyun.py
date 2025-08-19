import pygame
import sys
import random

pygame.init()

Font = pygame.font.SysFont(None, 30)
SW=1000
SH=600
screen = pygame.display.set_mode((SW, SH))
pygame.display.set_caption("OYUN")
Renk1=(65, 90, 150)
Renk2=(170, 185, 215)
Renk3=(235, 220, 175)
Renk4=(200, 150, 95)
Renk5= (50, 50, 50)
Renk1_TS = None
Renk2_TS = None
Renk_TS = None
Renk4_TS = None
Finish_TS = None
a = 1
P = 0
MW = 470

yazi = "melodi almak içim:SPACE"
yazi1 = 410
yazi2 = 380
image = pygame.image.load("start.png")
image = pygame.transform.scale(image, (547, 507))
İ = 123



M = ["_", "_", "_", "_", "_"]
MZ = True

def GM():
    global M, a, P, yazi,MZ
    if P >= 5:
        D = ["UP", "DOWN", "LEFT", "RIGHT", "W", "A", "S", "D"]
        M = random.choices(D, k=10)
    else:
        D = ["UP", "DOWN", "LEFT", "RIGHT"]
        M = random.choices(D, k=5) + [""] * 5
    MZ = None

    a = 1
    return M

def C():
    global Renk1,Renk2,Renk3,Renk4,Renk5,Renk_TS,M,P,Finish_TS,input_list,yazi,image,İ,MW,MZ
    M2 = input_list[:5]
    if any(x == "" for x in M2):
        Renk1=(65, 90, 150)
        Renk2=(170, 185, 215)
        Renk3=(235, 220, 175)
        Renk4=(200, 150, 95)
        Renk5= (50, 50, 50)
    elif M2 == M[:5]:
        Renk5= (80,160,80)
        image = pygame.image.load("yeah.png")
        image = pygame.transform.scale(image, (547, 507))
        İ = 200
        P = P+1
        if P == 2:
            yazi = "böyle devam adamım!"
        elif P == 5:
            yazi = "zorluk artırıldı, hadi koçum -_<"
            MW = 640
        else:
            yazi = "doğru!"
        if P == 10:
            Finish_TS = pygame.time.get_ticks()
        else:
            pass
    else:
        Renk5= (200, 80, 80)
        image = pygame.image.load("ohmygod.png")
        image = pygame.transform.scale(image, (547, 507))
        İ = 153
        P = 0
        yazi = "yanlış o_o"
    M = ["_", "_", "_", "_", "_"]
    MZ = True
    input_list = [""] * 10
    Renk_TS = pygame.time.get_ticks()
    return Renk3

def C2():
    global Renk1,Renk2,Renk3,Renk4,Renk5,Renk_TS,M,P,Finish_TS,input_list,yazi,İ,MZ
    M2 = (input_list[:10])
    if any(x == "" for x in M2):
        Renk1=(65, 90, 150)
        Renk2=(170, 185, 215)
        Renk3=(235, 220, 175)
        Renk4=(200, 150, 95)
        Renk5= (50, 50, 50)
    elif M2 == M[:10]:
        Renk5= (80,160,80)
        yazi = "doğru!"
        image = pygame.image.load("yeah.png")
        image = pygame.transform.scale(image, (547, 507))
        İ = 200
        P = P+1
        if P == 10:
            Finish_TS = pygame.time.get_ticks()
        else:
            pass
    else:
        Renk5= (200, 80, 80)
        image = pygame.image.load("ohmygod.png")
        image = pygame.transform.scale(image, (547, 507))
        İ = 153
        P = 0
        yazi = "yanlış o_o"
    M = ["_", "_", "_", "_", "_"]
    MZ = True
        
    input_list[:] = [""] * 10
    Renk_TS = pygame.time.get_ticks()
    return Renk3





a1 = ""
a2 = ""
a3 = ""
a4 = ""
a5 = ""
a6 = ""
a7 = ""
a8 = ""
a9 = ""
a10 = ""


input_list = [""] * 10

def Key(key, limit):
    global a,  Renk3, input_list
    input_list[a - 1] = key
    a += 1
    if a > limit:
        a = 1
        if limit == 5:
            Renk3 = C()
        else:
            C2()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if P >= 5:
                if event.key == pygame.K_UP:
                    Key("UP", 10)
                elif event.key == pygame.K_DOWN:
                    Key("DOWN", 10)
                elif event.key == pygame.K_LEFT:
                    Key("LEFT", 10)
                elif event.key == pygame.K_RIGHT:
                    Key("RIGHT", 10)
                elif event.key == pygame.K_w:
                    Key("W", 10)
                elif event.key == pygame.K_a:
                    Key("A", 10)
                elif event.key == pygame.K_s:
                    Key("S", 10)
                elif event.key == pygame.K_d:
                    Key("D", 10)
                elif event.key == pygame.K_SPACE:
                    a = 1
                    M = GM()
            else:
                if event.key == pygame.K_UP:
                    Key("UP", 5)
                elif event.key == pygame.K_DOWN:
                    Key("DOWN", 5)
                elif event.key == pygame.K_LEFT:
                    Key("LEFT", 5)
                elif event.key == pygame.K_RIGHT:
                    Key("RIGHT", 5)
                elif event.key == pygame.K_w:
                    Key("W", 5)
                elif event.key == pygame.K_a:
                    Key("A", 5)
                elif event.key == pygame.K_s:
                    Key("S", 5)
                elif event.key == pygame.K_d:
                    Key("D", 5)
                elif event.key == pygame.K_SPACE:
                    a = 1
                    M = GM()

    M_T = " ".join(M)
    M_R = Font.render(M_T, True , (0,0,0))
    Render = Font.render(yazi, True, (0,0,0))

    if MZ is not True:
        MW = Font.size(M_T)[0] + 20
    elif MZ == True:
        MW = 120
    

    yazi2 = 960 - Font.size(yazi)[0]
    yazi1 = yazi2 + 23




    screen.fill(Renk5)
    pygame.draw.rect(screen, (Renk4), (yazi2,98,800,200), border_radius=20)
    pygame.draw.rect(screen, (Renk3), (235,153,785,467), border_radius=20)
    pygame.draw.rect(screen, (Renk2), (20,70,120,53), border_radius=20)
    pygame.draw.rect(screen, (Renk1), (20,12,MW,53), border_radius=20) 
    screen.blit(image, (365, İ))
    
    

    screen.blit(Render, (yazi1,117))



    screen.blit(M_R, (40,30))

    puan_render = Font.render("Puan: " + str(P), True, (0, 0, 0))
    screen.blit(puan_render, (40, 87))

    

    if Renk_TS is not None:
        if pygame.time.get_ticks() - Renk_TS >= 2000:
            Renk1=(65, 90, 150)
            Renk2=(170, 185, 215)
            Renk3=(235, 220, 175)
            Renk4=(200, 150, 95)
            Renk5= (50, 50, 50)
            Renk_TS = None
    elif Finish_TS is not None:
        if pygame.time.get_ticks() - Finish_TS >= 3000:
            running = False

    pygame.display.update()

pygame.quit()
sys.exit()