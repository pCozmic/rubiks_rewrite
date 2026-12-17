import RPi.GPIO as GPIO
from cube import get_face, get_mod, F,R,B,L,U,D, Fp,Rp,Bp,Lp,Up,Dp
#init gpio
import time


enable_pins = [21,22,23,24,None, 25]
step_pin = 26
dir_pin = 27
button_pin = 28

GPIO.setmode(GPIO.BCM)

#set the pins to output
for pin in enable_pins:
    if pin != None:
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)

GPIO.setup(step_pin, GPIO.OUT)
GPIO.setup(dir_pin, GPIO.OUT)
GPIO.setup(button_pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)




def run(move_sequence : list):
    for i, move in enumerate(move_sequence):
        exec_move(move)


        
    
def set_dir(dir):
    GPIO.output(dir_pin, dir)


def enable(n):
    pin = enable_pins[n]
    if pin is None:
        return
    GPIO.output(pin, GPIO.HIGH)

def disable(n):
    pin = enable_pins[n]
    if pin is None:
        return
    GPIO.output(pin, GPIO.LOW)



def exec_move(move):
    #if the two consecutive moves are on opposite faces, we chain them.
    face = get_face(move)
    mod = get_mod(move)



    #undisable the current stepper
    enable(face)


    #set dir pin (take into account the wiring)
    if mod == 0 or mod == 1:
        dir = 0
    if mod == 2:
        dir = 1
    set_dir(dir)
    #TODO WIRING


    steps = 100 if mod == 1 else 50
    for i in range(steps):
        GPIO.output(step_pin, GPIO.HIGH)
        time.sleep(0.001)
        GPIO.output(step_pin, GPIO.LOW)
        time.sleep(0.001)


    #disable the stepper
    disable(face)


while True:
    if GPIO.input(button_pin) == GPIO.HIGH:
        print("button pressed")
        break
    
run([F,R,B,L,D])
