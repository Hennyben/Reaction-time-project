from gpiozero import MotionSensor , LED
from signal import pause
from time import sleep
import tm1637
import random

pir = MotionSensor(23)
ledR = LED(19)
ledG = LED(12)
display = tm1637.TM1637(clk=21, dio=20,)

motion = False
display.write([0, 0, 0, 0])
ledR.on()

display.show_colon = True
def motion():
    motion = True

def timer():
    display.show_colon = True
    X = 0
    ledG.on()
    ledR.off()
    while X < 999:

        X+=1
        print(X)
        if X < 99:
            display.show(str(0) + str(0) + str(X))
        else:
            display.show(str(0) + str(X))
        if pir.motion_detected:
        
            ledG.off()
            break
Y = 0
while Y !=100:
    Y = random.randint(0,1000000)
if Y== 100:

    timer()
ledR.on

#hile True:
  # pir.when_motion = ledR.on
  # pir.when_no_motion = ledR.off
#ause()