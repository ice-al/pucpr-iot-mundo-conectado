import network
import time
import dht
from machine import Pin
from umqtt.simple import MQTTClient


# Wi-Fi
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect("Wokwi-GUEST", "")

print("Conectando ao Wi-Fi...")

while not wifi.isconnected():
    time.sleep(0.5)

print("Wi-Fi conectado!")
print("IP:", wifi.ifconfig()[0])


# Sensor e relé
sensor = dht.DHT22(Pin(4))
rele = Pin(5, Pin.OUT)


# Blynk MQTT
broker = "ny3.blynk.cloud"
cliente_id = "alice_iot_somativa2_01"

BLYNK_AUTH_TOKEN = "COLE_SEU_AUTH_TOKEN_DO_DISPOSITIVO_AQUI"

mqtt = MQTTClient(
    cliente_id,
    broker,
    port=1883,
    user="device",
    password=BLYNK_AUTH_TOKEN,
    keepalive=45
)

print("Conectando ao Blynk...")
mqtt.connect()
print("Blynk conectado!")


# Tópicos Blynk
TOPICO_TEMPERATURA = b"ds/Temperature"
TOPICO_UMIDADE = b"ds/Humidity"
TOPICO_VENTILACAO = b"ds/VENTILACAO"


# Controle recebido do Blynk
ventilacao = 0


def mensagem_blynk(topico, mensagem):
    global ventilacao

    valor = int(mensagem)

    if valor == 1:
        rele.value(1)
        ventilacao = 1
        print("Ventilação: LIGADA pelo Blynk")
    else:
        rele.value(0)
        ventilacao = 0
        print("Ventilação: DESLIGADA pelo Blynk")


mqtt.set_callback(mensagem_blynk)
mqtt.subscribe(b"downlink/ds/VENTILACAO")


# Loop principal
while True:
    sensor.measure()

    temperatura = sensor.temperature()
    umidade = sensor.humidity()

    # Regra automática: acima ou igual a 30 °C, liga a ventilação.
    if temperatura >= 30:
        rele.value(1)
        ventilacao = 1
    else:
        ventilacao = rele.value()

    # Publicação MQTT/Blynk
    mqtt.publish(TOPICO_TEMPERATURA, str(temperatura))
    mqtt.publish(TOPICO_UMIDADE, str(umidade))
    mqtt.publish(TOPICO_VENTILACAO, str(ventilacao))

    # Exibição no terminal
    print("Temperatura:", temperatura, "°C")
    print("Umidade:", umidade, "%")
    print("Ventilação:", "LIGADA" if ventilacao == 1 else "DESLIGADA")
    print("Dados enviados via MQTT")
    print("-------------------------")

    # Verifica comandos recebidos do Blynk
    mqtt.check_msg()

    time.sleep(5)
