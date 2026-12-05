from machine import Pin, I2C
import ssd1306
import time

i2c = I2C(
    0,
    scl=Pin(1),
    sda=Pin(0),
    freq=400000
)

print("Devices:", i2c.scan())

oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)

oled.fill(0)
oled.text("HELLO WORLD!", 0, 0)
oled.text("Do I work?", 0, 20)
oled.text("LETS GO!", 0, 40)
oled.show()

print("Display test successful!")