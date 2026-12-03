
#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>

const int pinLDR = 34;
const int pinAgua = 35;
const int pinSound = 32;

const char* ssid = "NOMBRE_DE_TU_WIFI";
const char* password = "CONTRASEÑA_DE_TU_WIFI";

const char* mqtt_server = "192.168.68.117";
const int mqtt_port = 1883;

void setup() {
    Serial.begin(115200);
}

void loop() {
    int valorLDR = analogRead(pinLDR);
    int valorAgua = analogRead(pinAgua);
    int valorSound = analogRead(pinSound);

    Serial.print("Luz: ");
    Serial.println(valorLDR);

    Serial.print("Agua: ");
    Serial.println(valorAgua);

    Serial.print("Sound: ");
    Serial.println(valorSound);

    delay(2000);
}




