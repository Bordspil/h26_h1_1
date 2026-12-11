from machine import Pin, PWM
from time import sleep_ms
from neopixel import NeoPixel
from random import *

takki = [Pin(10, Pin.IN, Pin.PULL_UP), Pin(11, Pin.IN, Pin.PULL_UP), Pin(12, Pin.IN, Pin.PULL_UP), Pin(13, Pin.IN, Pin.PULL_UP)]
takki_stada_adur = [1, 1, 1, 1]
takki_stada = [1, 1, 1, 1]
# Buttons

led = [Pin(15, Pin.OUT), Pin(16, Pin.OUT), Pin(17, Pin.OUT), Pin(18, Pin.OUT)]
# The lights

wins1=0
wins2=0
#variables for both players' wins

bHist1 = []
bHist2 = []
#Button history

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
    
    while rett_val1==True:
        telj=0
        #picks a random light and adds it onto the list
        rand = randint(0, 3)
        bHist1.append(rand)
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
                # Checks if they pressed the right button
                if bHist1[telj]==0:
                    rett_val1=True
                    
                else:
                    rett_val1=False
                # Print is there to show output, and if there's more than one somehow, I did debounce wrong
                print("0")
                # Turns off the lights
                for x in range(4):
                    led[x].value(0)
                # Makes the next input on the list be read
                telj=telj+1
                
                break
            
            elif takki_stada_adur[1] == 1 and takki_stada[1] == 0:
                # Repeat
                if bHist1[telj]==1:
                    rett_val1=True
                else:
                    rett_val1=False
                    
                print("1")
                for x in range(4):
                    led[x].value(0)
                telj=telj+1
                break
            
            elif takki_stada_adur[2] == 1 and takki_stada[2] == 0:
                # Repeat
                if bHist1[telj]==2:
                    rett_val1=True
                else:
                    rett_val1=False
                    
                print("2")
                for x in range(4):
                    led[x].value(0)
                telj=telj+1
                break
            
            elif takki_stada_adur[3] == 1 and takki_stada[3] == 0:
                # Repeat
                if bHist1[telj]==3:
                    rett_val1=True
                else:
                    rett_val1=False
                    
                print("3")
                for x in range(4):
                    led[x].value(0)
                telj=telj+1
                break
            
            # #theendofdebouncebethegoat
            for x in range(4):
                takki_stada_adur[x] = takki_stada[x]
        # Turns off the lights... Again? Note to remove the ones in the while loop above
        for x in range(4):
            led[x].value(0)
            # Wait
        sleep_ms(1000)
