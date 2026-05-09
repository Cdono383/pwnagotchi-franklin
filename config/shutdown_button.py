import RPi.GPIO as GPIO
import subprocess
import time

# Wait for system to fully boot before listening
time.sleep(30)

GPIO.setmode(GPIO.BCM)
GPIO.setup(3, GPIO.IN, pull_up_down=GPIO.PUD_UP)

while True:
    if GPIO.input(3) == GPIO.LOW:
        time.sleep(0.5)
        if GPIO.input(3) == GPIO.LOW:
            subprocess.run(["sudo", "shutdown", "-h", "now"])
    time.sleep(0.1)
