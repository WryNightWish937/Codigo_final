#include <Arduino.h>
#include <DHT.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

const int pinMotion = 3;
const int pinDHT = 2;

DHT dht(pinDHT, DHT11);
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
    Serial.begin(115200);
    pinMode(pinMotion, INPUT);
    dht.begin();

    Wire.begin();

    lcd.init();
    lcd.backlight();

    lcd.setCursor(0, 0);
    lcd.print("Invernadero");
}

void loop() {
    int valorMotion = digitalRead(pinMotion);
    float temperatura = dht.readTemperature();
    float humedad = dht.readHumidity();

    if (isnan(temperatura) || isnan(humedad)) {
        Serial.println("Error al leer el DHT11");
        delay(2000);
        return;
    }

    Serial.print("Temperatura: ");
    Serial.println(temperatura);

    Serial.print("Humedad: ");
    Serial.println(humedad);

    if (valorMotion == HIGH) {
        Serial.println("Movimiento detectado");
    } else {
        Serial.println("Sin movimiento");
    }

    lcd.clear();

    lcd.setCursor(0, 0);
    lcd.print("Temp:");
    lcd.print(temperatura, 1);
    lcd.print("C");

    lcd.setCursor(0, 1);
    lcd.print("Hum:");
    lcd.print(humedad, 1);
    lcd.print("%");

    delay(2000);
}
