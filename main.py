from machine import Pin, I2C
import bme280, ssd1306
import time

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
sensor = None
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

while True:
    try:
        devices = i2c.scan()
        print(devices)

        if(0x76 not in devices):
            print("undetected BME280")
            oled.fill(0)
            oled.text("No BME280", 0, 0)
            oled.show()
            sensor = None
        else:
            if sensor == None:
                print("active BME280")
                sensor = bme280.BME280(i2c=i2c)

            temperature, pressure, humidity = sensor.values
            celciusTemp = float(temperature.replace("C", ""))
            farenheitTemp = round(celciusTemp*1.8 + 32, 2)

            oled.fill(0)
            oled.text("Weather Forcast", 0, 0)
            oled.text("Temp: " + str(farenheitTemp) + "F", 0, 16)
            oled.text("Humidity: " + str(humidity), 0, 32)
            oled.text("Pressure: " + str(pressure), 0, 48)
            oled.show()


    except OSError as error:
        print("Communication error: ", error)
        sensor = None

    time.sleep(0.1)