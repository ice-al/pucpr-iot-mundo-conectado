# Internet das Coisas em um Mundo Conectado

Disciplina do curso de Análise e Desenvolvimento de Sistemas da PUCPR (2026/2).

## Atividade Somativa 2: sistema IoT de monitoramento e controle de ambiente

ESP32 simulado no Wokwi com sensor DHT22 e módulo de relé, programado em MicroPython. As leituras de temperatura e umidade são publicadas por MQTT em um dashboard no Blynk Cloud. A partir de 30 °C a ventilação (relé) liga sozinha; abaixo disso, ela pode ser comandada pelo interruptor do dashboard. A comunicação foi validada com o MQTTX.

- Simulação no Wokwi: https://wokwi.com/projects/474835574449575937
- Vídeo de demonstração: https://youtu.be/ViYnqxdDvFg
- Código principal: [main.py](main.py) (preencha `BLYNK_AUTH_TOKEN` com o token do seu dispositivo no Blynk)
- Teste inicial do sensor: [teste_sensor.py](teste_sensor.py)
- Descrição do projeto: [descricao-projeto.pdf](descricao-projeto.pdf)
- Capturas de tela dos testes: [capturas](capturas)

Ligações: DHT22 no GPIO 4 e relé no GPIO 5. Datastreams do Blynk: V0 temperatura, V1 umidade, V2 ventilação.
