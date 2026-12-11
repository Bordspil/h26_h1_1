from machine import Pin, PWM
from time import sleep_ms
from neopixel import NeoPixel
from random import *

takki = [Pin(15, Pin.IN, Pin.PULL_UP), Pin(16, Pin.IN, Pin.PULL_UP), Pin(17, Pin.IN, Pin.PULL_UP), Pin(18, Pin.IN, Pin.PULL_UP)]
takki2 = [Pin(38, Pin.IN, Pin.PULL_UP), Pin(37, Pin.IN, Pin.PULL_UP), Pin(36, Pin.IN, Pin.PULL_UP), Pin(35, Pin.IN, Pin.PULL_UP)]
takki_stada_adur = [1, 1, 1, 1]
takki_stada = [1, 1, 1, 1]
# Buttons

led = [Pin(11, Pin.OUT), Pin(12, Pin.OUT), Pin(13, Pin.OUT), Pin(14, Pin.OUT)]
led2 = [Pin(42, Pin.OUT), Pin(41, Pin.OUT), Pin(40, Pin.OUT), Pin(39, Pin.OUT)]
neo = NeoPixel(Pin(4), 24)
neo2 = NeoPixel(Pin(45), 24)

win1neo = NeoPixel(Pin(5), 4)
win2neo = NeoPixel(Pin(2), 4)
# The lights

hatalari = PWM(Pin(1), 20000)
# Speaker

wins1=0
wins2=0
#variables for both players' wins

bHist1 = []
bHist2 = []
#Button history

tHist1 = 0
tHist2 = 0
#list for turns

# while loop as long as list
# list for each player for button history
# each list item is 0 to 3 to signify a button
# Append a new random number at the beginning of every round
# every time a round starts, It turns orange

# Change the location for "telj=0" to somewhere else and put an if to tell it when to reset and when not to

# Variables to remember if the players actually got something right or not
rett_val1=True
rett_val2=True
# The game begins
while True:
    neo.fill([0, 0, 0])
    neo.write()
    neo2.fill([0, 0, 0])
    neo2.write()
    while rett_val1==True:
        telj=0
        #picks a random light and adds it onto the list
        rand = randint(0, 3)
        bHist1.append(rand)
        tHist1=len(bHist1)
        #play the sequence
        for x in bHist1:
            led[x].value(1)
            sleep_ms(200)
            led[x].value(0)
            sleep_ms(200)
        print(bHist1)
        # Wait
        sleep_ms(1000)
        #Now play once all the lights are on
        for x in range(4):
            led[x].value(1)
        # 10.12.2026/note: add another a while loop here future me, and make it work somehow, I know you(I) can do it
        # #debouncebethegoat
        while True:
            for x in range(4):
                takki_stada[x] = takki[x].value()
                
            if takki_stada_adur[0] == 1 and takki_stada[0] == 0:
                # #theendofdebouncebethegoat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                # Checks if they pressed the right button
                if bHist1[telj]==0:
                    neo[telj]=[0, 50, 50]
                    neo.write()
                    rett_val1=True
                    
                else:
                    rett_val1=False
                # Print is there to show output, and if there's more than one somehow, I did debounce wrong
                print("0")
                
                # Makes the next input on the list be read
                telj=telj+1
                if telj==tHist1 or rett_val1==False:
                    break
            
            elif takki_stada_adur[1] == 1 and takki_stada[1] == 0:
                # Repeat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                if bHist1[telj]==1:
                    neo[telj]=[0, 50, 50]
                    neo.write()
                    rett_val1=True
                else:
                    rett_val1=False
                    
                print("1")
                
                telj=telj+1
                if telj==tHist1 or rett_val1==False:
                    break
            
            elif takki_stada_adur[2] == 1 and takki_stada[2] == 0:
                # Repeat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                if bHist1[telj]==2:
                    neo[telj]=[0, 50, 50]
                    neo.write()
                    rett_val1=True
                else:
                    rett_val1=False
                    
                print("2")
                
                telj=telj+1
                if telj==tHist1 or rett_val1==False:
                    break
            
            elif takki_stada_adur[3] == 1 and takki_stada[3] == 0:
                # Repeat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                if bHist1[telj]==3:
                    neo[telj]=[0, 50, 50]
                    neo.write()
                    rett_val1=True
                else:
                    rett_val1=False
                    
                print("3")
                
                telj=telj+1
                if telj==tHist1 or rett_val1==False:
                    break
            
            # #theendofdebouncebethegoat
            for x in range(4):
                takki_stada_adur[x] = takki_stada[x]
        # Turns off the lights
        for x in range(4):
            led[x].value(0)
            # Wait
        sleep_ms(1000)
        
        
    while rett_val2==True:
        telj=0
        #picks a random light and adds it onto the list
        rand = randint(0, 3)
        bHist2.append(rand)
        tHist2=len(bHist2)
        #play the sequence
        for x in bHist2:
            led2[x].value(1)
            sleep_ms(200)
            led2[x].value(0)
            sleep_ms(200)
        print(bHist2)
        # Wait
        sleep_ms(1000)
        #Now play once all the lights are on
        for x in range(4):
            led2[x].value(1)
        # 10.12.2026/note: add another a while loop here future me, and make it work somehow, I know you(I) can do it
        # #debouncebethegoat
        while True:
            for x in range(4):
                takki_stada[x] = takki2[x].value()
                
            if takki_stada_adur[0] == 1 and takki_stada[0] == 0:
                # #theendofdebouncebethegoat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                # Checks if they pressed the right button
                if bHist2[telj]==0:
                    neo2[telj]=[0, 50, 50]
                    neo2.write()
                    rett_val2=True
                    
                else:
                    rett_val2=False
                # Print is there to show output, and if there's more than one somehow, I did debounce wrong
                print("0")
                
                # Makes the next input on the list be read
                telj=telj+1
                if telj==tHist2 or rett_val2==False:
                    break
            
            elif takki_stada_adur[1] == 1 and takki_stada[1] == 0:
                # Repeat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                if bHist2[telj]==1:
                    neo2[telj]=[0, 50, 50]
                    neo2.write()
                    rett_val2=True
                else:
                    rett_val2=False
                    
                print("1")
                
                telj=telj+1
                if telj==tHist2 or rett_val2==False:
                    break
            
            elif takki_stada_adur[2] == 1 and takki_stada[2] == 0:
                # Repeat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                if bHist2[telj]==2:
                    neo2[telj]=[0, 50, 50]
                    neo2.write()
                    rett_val2=True
                else:
                    rett_val2=False
                    
                print("2")
                
                telj=telj+1
                if telj==tHist2 or rett_val2==False:
                    break
            
            elif takki_stada_adur[3] == 1 and takki_stada[3] == 0:
                # Repeat
                for x in range(4):
                    takki_stada_adur[x] = takki_stada[x]
                if bHist2[telj]==3:
                    neo2[telj]=[0, 50, 50]
                    neo2.write()
                    rett_val2=True
                else:
                    rett_val2=False
                    
                print("3")
                
                telj=telj+1
                if telj==tHist2 or rett_val2==False:
                    break
            
            # #theendofdebouncebethegoat
            for x in range(4):
                takki_stada_adur[x] = takki_stada[x]
        # Turns off the lights
        for x in range(4):
            led2[x].value(0)
            # Wait
        sleep_ms(1000)
    if bHist1==bHist2:
        wins1=wins1+1
        wins2=wins2+1
        win1neo[wins1]
        win2neo[wins2]
        
    elif bHist1<bHist2:
        wins2=wins2+1
    elif bHist1>bHist2:
        wins1=wins1+1