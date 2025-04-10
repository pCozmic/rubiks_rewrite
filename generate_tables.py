#method to generate the distance tables

from collections import deque
import time
from stage_util import get_stage_coord, Stage, cube_from_coord
from cube import RCube, Move, inverse
from cube import F, R, B, L, U, D
from cube import  F2, R2, B2, L2, U2, D2
from cube import Fp, Rp, Bp, Lp, Up, Dp
from copy import deepcopy
import numpy as np


def gen_stage_one():

    available_moves = [F, R, B, L, D, F2, R2, B2, L2, D2, Fp, Rp, Bp, Lp, Dp]
    states_by_depth = []

    solved_state = get_stage_coord(Stage.ONE, RCube())
    states_by_depth.append([get_stage_coord(Stage.ONE, RCube())])
    states_added = 1

    #we can index each state by a number 0-2047 so we use this to efficiently keep
    #track of the states we found already
    found = [0 for i in range(2048)]
    found[solved_state] = 1

    while states_added != 0:
        states_added = 0
        states_by_depth.append([])
        for state in states_by_depth[-2]:
            #maybe this is stupid TODO
            cube = cube_from_coord(Stage.ONE,state)
             #todo this doesnt exist
            for move in available_moves:
                cube.apply_move(move)
                new_coord = get_stage_coord(Stage.ONE, cube)
                #if we havent found this yet, add it
                if not found[new_coord]:
                    states_added += 1
                    found[new_coord] = 1
                    states_by_depth[-1].append(new_coord)
                cube.apply_move(inverse(move))
        print(f"Found {states_added} states at depth {len(states_by_depth)-2}")
    #if we are here it means we have found every state, but to make sure
    if 0 in found:
        raise Exception("Missed a state")

    #ok now we are sure, so we save this info to a file. 
    #the file will just be 2048 bytes. the byte at position i corresponds to the distance.

    stage_one_data = bytearray([0xFF] * 2048)

    for depth, states in enumerate(states_by_depth):
        for state in states:
            stage_one_data[state] = depth

    # Write to file
    with open("stage_one", "wb") as f:
        f.write(stage_one_data)
        
def gen_stage(available_moves, to_coord, from_coord, found_shape):

    states_by_depth = []

    solved_state = to_coord(RCube())
    states_by_depth.append([solved_state])
    states_added = 1

    #to keep track of the states we found we initialize the found matrix
    found = np.zeros(shape=found_shape, dtype=bool)
    found[solved_state] = True

    while states_added != 0:
        states_added = 0
        states_by_depth.append([])

        #we want to indicate the time it took to fully explore this depth
        #and display it at the end
        curr_time = time.time()

        for state in states_by_depth[-2]:

            if(len(states_by_depth[-1])%10000 == 0):
                print(len(states_by_depth[-1]))

            

            #maybe this is stupid TODO
            cube = from_coord(state)


            for move in available_moves:
                cube.apply_move(move)
                new_coord = to_coord(cube)
                #if we havent found this yet, add it
                if not found[new_coord]:
                    states_added += 1
                    found[new_coord] = True
                    states_by_depth[-1].append(new_coord)
                cube.apply_move(inverse(move))

            del cube
        time_elapsed = time.time() - curr_time

        print(f"Found {states_added} states at depth {len(states_by_depth)-1} in {time_elapsed} seconds")
    #if we are here it means we have found every state, but to make sure
    if False in found:
        raise Exception("Missed a state")
    

def gen_stage_full(available_moves, to_coord, found_shape, cube_like):
    

    found = np.zeros(shape=found_shape, dtype=bool)

    solved_state = cube_like()
    current_depth = deque([solved_state])
    states_added = 1
    found[to_coord(solved_state)] = True
    depth = 0

    while states_added != 0:

        curr_time = time.time()

        depth += 1
        states_added = 0
        last_depth = current_depth
        current_depth = deque()

        while last_depth:
            state = last_depth.popleft()

            
            #basically state is a cube_like so we can apply moves

            for move in available_moves:
                state.apply_move(move)
                new_coord = to_coord(state)

                if not found[new_coord]:
                    state_copy = deepcopy(state)
                    current_depth.append(state_copy)
                    states_added += 1
                    found[new_coord] = True
                state.apply_move(inverse(move))

        time_elapsed = time.time() - curr_time

        print(f"Found {states_added} states at depth {depth} in {time_elapsed} seconds")





    
"""
available_moves = [F, R, B, L, D, F2, R2, B2, L2, D2, Fp, Rp, Bp, Lp, Dp]
to_coord = lambda cube : get_stage_coord(Stage.ONE, cube)
from_coord = lambda state : cube_from_coord(Stage.ONE, state)
gen_stage(available_moves, to_coord, from_coord, (2048,))"""





"""
available_moves = [F, R, B, L, D, F2, R2, B2, L2, D2, Fp, Rp, Bp, Lp, Dp]
to_coord = lambda cube : get_stage_coord(Stage.ONETWO, cube)
from_coord = lambda state : cube_from_coord(Stage.ONETWO, state)
gen_stage(available_moves, to_coord, from_coord, (2048, 3**7, 495))
"""
#gen_stage_full(available_moves, to_coord, (2048, 3**7, 495), RCube)