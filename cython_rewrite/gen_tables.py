#method to generate the distance tables

from collections import deque
import time
from cube import RCube, get_inverse, Stage, duplicate_cube
from cube import F, R, B, L, U, D
from cube import  F2, R2, B2, L2, U2, D2
from cube import Fp, Rp, Bp, Lp, Up, Dp
import numpy as np


def gen_stage_one():

    available_moves = [F, R, B, L, U, D, F2, R2, B2, L2, D2, Fp, Rp, Bp, Lp, Up, Dp]
    states_by_depth = []

    solved_state = RCube()
    states_by_depth.append([solved_state])
    states_added = 1

    #we can index each state by a number 0-2047 so we use this to efficiently keep
    #track of the states we found already
    found = np.zeros(2048*495*2187, dtype=bool)
    found[solved_state.get_coord(Stage.ONETWO)] = 1

    while states_added != 0:
        
        start_time = time.time()
        
        states_added = 0
        states_by_depth.append([])
        for cube in states_by_depth[-2]:
            
            for move in available_moves:
                cube.apply_move(move)
                new_coord = cube.get_coord(Stage.ONETWO)
                #if we havent found this yet, add it
                if not found[new_coord]:
                    states_added += 1
                    found[new_coord] = 1
                    states_by_depth[-1].append(duplicate_cube(cube))
                cube.apply_move(get_inverse(move))
        print(f"Found {states_added} states at depth {len(states_by_depth)-2} in {time.time()-start_time} seconds")

        if len(states_by_depth) == 7:
            pass#break
    #if we are here it means we have found every state, but to make sure
    if 0 in found:
        raise Exception("Missed a state")


        

    
gen_stage_one()