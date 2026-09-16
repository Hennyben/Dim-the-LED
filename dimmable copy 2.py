from gpiozero import RotaryEncoder
from gpiozero import PWMLED

rotor = RotaryEncoder(16, 20, wrap=True, max_steps=180) # DT goes to 16, CLK goes to 20
rotor.steps = -180
led = PWMLED (18)

while True:
    x = (rotor.steps + 180) / 360
    led.value = x
