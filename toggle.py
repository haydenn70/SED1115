from machine import Pin
import time

led = Pin(18, Pin.OUT)   # LED pin
button = Pin(22, Pin.IN, Pin.PULL_DOWN)  # Button pin

led_state = False
last_button = 0

while True:
    current = button.value()
    if current == 1 and last_button == 0:  # Detect button press
        led_state = not led_state         # Toggle LED state
        led.value(led_state)
        time.sleep_ms(200)                # Simple debounce
    last_button = current
