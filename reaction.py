#Import compenents
from gpiozero import MotionSensor , LED
from signal import pause
from time import sleep
import tm1637
import random

pir = MotionSensor(23)
ledR = LED(19)
ledG = LED(12)
display = tm1637.TM1637(clk=21, dio=20,)

#Clear display when the progaram starts and turn on the red light
display.write([0, 0, 0, 0])
ledR.on()


def timer():
 #Turns the red light off and the blue light on when the timer function starts
    X = 0
    ledG.on()
    ledR.off()
#Makes the timer finish at 9.99 seconds if there is no input
    while X < 999:
#Displays the running timer on the 4 digit display and offsets the numbers based on the amount of integers so the numbers are formatted correctly
        X+=1
        print(X)
        if X < 99:
            display.show(str(0) + str(0) + str(X))
        else:
            display.show(str(0) + str(X))
#Stops the function to pasue the timer when motion is detected from the motion sensor and turns the blue light off
        if pir.motion_detected:
        
            ledG.off()
            break
#Makes Y a random number until it becomes 100 to start the function timer() This is done to achive a delayed, random start after running the program
Y = 0
while Y !=100:
    Y = random.randint(0,1000000)
if Y== 100:

    timer()
ledR.on()
sleep(10)


  # pir.when_motion = ledR.on
  # pir.when_no_motion = ledR.off
#ause()
