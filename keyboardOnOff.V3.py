from machine import Pin
from time import sleep

led, estado = Pin(2,Pin.OUT), 0
led.off()

while True:
    try:
        valor = int(input("Digite [1] ou [0] para ligar/desligar o led : "))
        if valor == 0 or valor == 1:
            if estado == valor :
                print("O led já está ligado" if valor == 1 else "O led já está desligado")
            elif estado != valor:
                print("ligando..."if valor == 1 else "desligando...")
                sleep(1)
                led.value(valor)    
                estado = valor
    except ValueError:
        print("Erro! Digite [0], [1] ou [S]")

