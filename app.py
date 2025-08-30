import pygame
import sys
from pygame.locals import *
import numpy as np
from keras.models import load_model
import cv2 #for reading image

WINDOWSIZEX=640
WINDOWSIZEY=480
BOUNDARYINC=5
WHITE=(255,255,255)
BLACK=(0,0,0)
RED=(255,0,0)

IMAGESAVE=False
MODEL=load_model('bestmodel.h5')
LABEL={0:'Zero',1:'One',2:'Two',3:'Three',4:'Four'
       ,5:'Five',6:'Six',7:'Seven',8:'Eight',9:'Nine'}
number_xcord=[]
number_ycord=[]

PREDICT=True
#initialze our pygame
pygame.init()
FONT=pygame.font.Font('freesansbold.ttf',18)

DISPLAYSURF=pygame.display.set_mode((WINDOWSIZEX,WINDOWSIZEY))
pygame.display.set_caption('Digit Recognizer')
img_cnt=1
iswriting=False

def center_image(image):
    coords = cv2.findNonZero((image > 0).astype(np.uint8))
    x, y, w, h = cv2.boundingRect(coords)
    digit = image[y:y+h, x:x+w]
    size = max(w, h)
    padded = np.zeros((size, size), dtype=np.uint8)
    padded[(size-h)//2:(size-h)//2+h, (size-w)//2:(size-w)//2+w] = digit
    return cv2.resize(padded, (28, 28))

while True:
    for event in pygame.event.get():
        if event.type==QUIT:
            pygame.quit()
            sys.exit()
        if event.type==MOUSEMOTION and iswriting:
            x_cord,y_cord=event.pos
            pygame.draw.circle(DISPLAYSURF,WHITE,(x_cord,y_cord),4,0)
            number_xcord.append(x_cord)
            number_ycord.append(y_cord)
        if event.type==MOUSEBUTTONDOWN:
            iswriting=True
        if event.type==MOUSEBUTTONUP:
            iswriting=False
            number_xcord=sorted(number_xcord)
            number_ycord=sorted(number_ycord)

            rect_min_x,rect_max_x=max(number_xcord[0]-BOUNDARYINC,0),min(WINDOWSIZEX,number_xcord[-1]+BOUNDARYINC)
            rect_min_y = number_ycord[0] - BOUNDARYINC
            rect_max_y = min(number_ycord[-1] + BOUNDARYINC, WINDOWSIZEY)
            number_xcord=[]
            number_ycord=[]
            img_arr = np.array(pygame.PixelArray(DISPLAYSURF))[rect_min_x:rect_max_x, rect_min_y:rect_max_y].T.astype(np.uint8)
            if IMAGESAVE:
                cv2.imwrite('image.png', img_arr)
                img_cnt += 1

            if PREDICT:
                img_arr = img_arr.astype(np.uint8)
                if len(img_arr.shape) == 3 and img_arr.shape[2] == 3:
                    img_arr = cv2.cvtColor(img_arr, cv2.COLOR_RGB2GRAY)
                image = cv2.resize(img_arr, (28, 28))
                _, image = cv2.threshold(image, 128, 255, cv2.THRESH_BINARY)
                image = center_image(image)
                image = cv2.GaussianBlur(image, (3, 3), 0)
                image = image / 255.0
                image = image.reshape(1, 28, 28, 1)
                pred = MODEL.predict(image)
                label = str(LABEL[np.argmax(pred)])
                # Draw red boundary
                pygame.draw.rect(DISPLAYSURF, RED, (rect_min_x, rect_min_y, rect_max_x - rect_min_x, rect_max_y - rect_min_y), 2)
                text_surface = FONT.render(label, True, RED, WHITE)
                text_rect = text_surface.get_rect()
                text_rect.left, text_rect.top = rect_min_x, rect_min_y
                DISPLAYSURF.blit(text_surface, text_rect)
            if event.type==KEYDOWN:
                if event.unicode=='n':
                    DISPLAYSURF.fill(BLACK)

    pygame.display.update()
