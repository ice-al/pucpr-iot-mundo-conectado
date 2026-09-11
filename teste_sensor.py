# atividadeSomativa2.py
# Autor Alice Fernanda Soldi Nardelli

import dht
from machine import Pin
import time

sensor = dht.DHT11(Pin(4))

while True:
    sensor.measure()

    temperatura = sensor.temperature()
    umidade = sensor.humidity()

    print("Temperatura:", temperatura, "°C")
    print("Umidade:", umidade, "%")
    print("----------------------")

    time.sleep(70)