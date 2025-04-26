import RPi.GPIO as GPIO
import time

# Define Pi GPIO pins connected to the shift register
DATA_PIN = 0
CLOCK_PIN = 2
LATCH_PIN = 3

# Setup GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup([DATA_PIN, CLOCK_PIN, LATCH_PIN], GPIO.OUT)

def shift_out(byte_value):
    GPIO.output(LATCH_PIN, GPIO.LOW) # Prepare to shift data
    for i in range(8):
        bit = (byte_value >> (7 - i)) & 1 # Get MSB first
        GPIO.output(DATA_PIN, bit)
        # Pulse the shift clock
        GPIO.output(CLOCK_PIN, GPIO.HIGH)
        GPIO.output(CLOCK_PIN, GPIO.LOW)
    # Pulse the latch clock to output data
    GPIO.output(LATCH_PIN, GPIO.HIGH)

try:
    print("Enabling motors (LOW)...")
    # Q0-Q4 LOW, Q5-Q7 don't care (set LOW) -> 0b00000000 = 0
    shift_out(0)
    time.sleep(5)

    print("Disabling motors (HIGH)...")
    # Q0-Q4 HIGH, Q5-Q7 don't care (set LOW) -> 0b11111000 = 248
    shift_out(248) # Use 248 to set Q0-Q4 HIGH

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("Exiting")
finally:
    print("Cleaning up GPIO")
    GPIO.cleanup()