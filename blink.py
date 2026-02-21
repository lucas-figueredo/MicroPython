from machine import Pin
from time import sleep

led = Pin(2,Pin.OUT) # É o pino do led onbord
while True:
    led.on()
    sleep(0.3)
    led.off()
    sleep(0.3)
    