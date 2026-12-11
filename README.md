# Reaction-time-project
## What it does:
It uses a motion sensor to detect movement to stop a randomly starting timer to test someone's reaction time
It solves the problem of not reacting to things fast enough, whether in games or sports.

## Materials:
Raspberry pi, 
Breadboard, 
Blue LED, 
Red LED, 
SKU-4319 Motion sensor, 
4 digit display v1.2, 
7 M/F wires, 
4 M/M wires, 

## How to wire it:
Connect the 4 pins on a 4 digit display to a GND, 2 GPIO pins and 3v3 pin

<img width="1304" height="401" alt="image" src="https://github.com/user-attachments/assets/8ab2cbc6-674d-4b22-8988-2eb8f8fa6e26" />

Connect the 3 pins on a motion sensor to a GND, GPIO pin, and a 5v pin

<img width="429" height="336" alt="image" src="https://github.com/user-attachments/assets/35078998-4086-4719-b5cd-bb0780f0a998" />

Connect the long side(anode) to a GPIO pin, make sure to use resistor or the LED will explode. Connect the short side(cathode) to a GND pin

<img width="420" height="310" alt="image" src="https://github.com/user-attachments/assets/774472de-3d99-48d2-a915-b2d882718523" />


## Pictures:

<img width="4032" height="3024" alt="IMG_2386" src="https://github.com/user-attachments/assets/dbb3a83f-6722-4092-a2bb-a8947907f8df" />
<img width="4032" height="3024" alt="IMG_2385" src="https://github.com/user-attachments/assets/005d7a52-afb3-416f-bc23-8ee9506e02ca" />

## How to run the Program:
Click start, The red light will turn on, wait for the blue light to turn on and the timer to start. remove the duck in however long it takes you to
react, the red light will turn back on and the timer will stop and that is your reaction time

## Resources:
https://gpiozero.readthedocs.io/en/stable/recipes.html#motion-sensor, 
https://forums.raspberrypi.com/viewtopic.php?t=204237, 
https://thingsdaq.org/2022/10/02/7-segment-led-display-with-raspberry-pi/, 
https://iotbytes.wordpress.com/contro, 
https://gpiozero.readthedocs.io/en/stable/recipes.html#motion-sensor, 
https://forums.raspberrypi.com/viewtopic.php?t=204237
https://thingsdaq.org/2022/10/02/7-segment-led-display-with-raspberry-pi/
https://iotbytes.wordpress.com/control-raspberry-pi-gpio-pins-with-picore-and-rpi-gpio/
https://thingsdaq.org/2022/10/02/7-segment-led-display-with-raspberry-pi/
