from machine import Pin
from time import sleep

led = Pin(2,Pin.OUT)
led.off()
while True:
    value = int(input("liga/desliga:(1/0) "))
    if value == 1:
        led.on()
    elif value == 0:
        led.off()
    else:
        print("Desligando...")