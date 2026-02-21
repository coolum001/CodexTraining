"""MicroPython ESP32 program to scan I2C and display text on an SSD1306 OLED."""

# Created: 2026-02-21 23:07:36 +10:00
# Created by: Codex (GPT-5)

from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
import time

# Common ESP32 I2C pins (change if your wiring is different)
SCL_PIN = 22
SDA_PIN = 21

# OLED size (usually 128x64 or 128x32)
WIDTH = 128
HEIGHT = 64

# Create I2C bus
i2c = I2C(0, scl=Pin(SCL_PIN), sda=Pin(SDA_PIN), freq=400000)

# Scan I2C bus and print detected devices
devices = i2c.scan()
if devices:
    print("I2C devices found:", len(devices))
    for d in devices:
        print(" - Decimal:", d, " Hex:", hex(d))
else:
    print("No I2C devices found.")

# Initialize OLED (SSD1306 is commonly at 0x3C)
oled = SSD1306_I2C(WIDTH, HEIGHT, i2c)

def show_message(lines):
    oled.fill(0)
    for i, line in enumerate(lines):
        oled.text(line, 0, i * 10)
    oled.show()

# Initial display
show_message([
    "Hello, ESP32!",
    "MicroPython OLED",
    "WaterQualityApp"
])

counter = 0
while True:
    show_message([
        "OLED Running...",
        "Count: {}".format(counter),
        "Time: {}s".format(counter)
    ])
    counter += 1
    time.sleep(1)
