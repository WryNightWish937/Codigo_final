import paho.mqtt.client as mqtt

broker = "localhost"
port = 1883

datos = {}

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

def on_message(client, userdata, msg):
    sensor = msg.topic.split("/")[-1]
    valor = msg.payload.decode()

    datos[sensor] = valor

    print(datos)

client.on_message = on_message

client.connect(broker, port)

client.subscribe("invernadero/#")

if __name__ == "__main__":
    client.loop_forever()
else:
    client.loop_start()