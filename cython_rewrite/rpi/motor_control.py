#init gpio
import time




def run(move_sequensce : list):
    for move in move_sequence:

        #undisable the current stepper


        #set dir pin (take into account the wiring)
        set_dir()

        for i in range(50):
            time.sleep(0.001)
            #pin high


            time.sleep(0.001)
            #pin low

        #disable the stepper
    
def set_dir(i, dir):

def enable(i):
    