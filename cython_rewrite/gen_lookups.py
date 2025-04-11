#we want to generate the lookup tables for ms, ef, ct coordinates;
#the tables that tell us how each move changes the coordinates of the cube

from coord_util import get_coord, Coord
from cube import RCube, moves_flat, duplicate_cube, get_inverse, get_face, get_mod, F,R,B,L,U,D, Fp,Rp,Bp,Lp,Up,Dp, F2,R2,B2,L2,U2,D2
import numpy as np
from random import randint

MAX_MS, MAX_CT, MAX_EF, MAX_CP, MAX_MSP = 495, 2187, 2048, 40320, 24


lookup_ms = np.full((MAX_MS, 6, 3),65535, dtype=np.uint16)
lookup_ef = np.full((MAX_EF, 6, 3),65535, dtype=np.uint16)
lookup_ct = np.full((MAX_CT, 6, 3),65535, dtype=np.uint16)


def gen_lookup(moves, coord_id, lookup):

    states_by_depth = [[RCube()]]
    while 65535 in lookup:
        curr_level = []
        for cube in states_by_depth[-1]:
            coord = get_coord(cube, coord_id)
            for move in moves:
                i,j = get_face(move), get_mod(move)
                if lookup[coord, i,j] == 65535:
                    cube.apply_move(move)
                    lookup[coord, i, j] = get_coord(cube, coord_id)
                    curr_level.append(duplicate_cube(cube))
                    cube.apply_move(get_inverse(move))
        
        states_by_depth.append(curr_level)

        found = len(curr_level)
        print(f"    found {found} elements at depth {len(states_by_depth)}")
        if found == 0:
            break
    if 65535 in lookup:
        print(f"only {np.count_nonzero(lookup == 65535)} elements filled in")


    


#note: this might be the worst way to do this but it takes so little time that it doesnt matter
def gen_lookups():


    #we basically will do a BFS
    states_by_depth = [[RCube()]]

    while 65535 in lookup_ms:
        curr_level = []
        for cube in states_by_depth[-1]:
            coord = get_coord(cube, Coord.MS)
            if lookup_ms[coord, 0, 0] == 65535:

                for move in moves_flat:
                    cube.apply_move(move)
                    lookup_ms[coord, get_face(move), get_mod(move)] = get_coord(cube, Coord.MS)
                    curr_level.append(duplicate_cube(cube))
                    cube.apply_move(get_inverse(move))
        states_by_depth.append(curr_level)

        found = len(curr_level)
        print(f"found {found} elements in ms")
        if found == 0:
            break
    if 65535 in lookup_ms:
        print("err in ms")

    states_by_depth = [[RCube()]]

    while 65535 in lookup_ef:
        curr_level = []
        for cube in states_by_depth[-1]:
            coord = get_coord(cube, Coord.EF)
            if lookup_ef[coord, 0, 0] == 65535:

                for move in moves_flat:
                    cube.apply_move(move)
                    lookup_ef[coord, get_face(move), get_mod(move)] = get_coord(cube, Coord.EF)
                    curr_level.append(duplicate_cube(cube))
                    cube.apply_move(get_inverse(move))
        states_by_depth.append(curr_level)

        
        found = len(curr_level)
        print(f"found {found} elements in ef")
        if found == 0:
            break
    if 65535 in lookup_ef:
        print("err in ef")

    states_by_depth = [[RCube()]]

    while 65535 in lookup_ct:
        curr_level = []
        for cube in states_by_depth[-1]:
            coord = get_coord(cube, Coord.CT)
            if lookup_ct[coord, 0, 0] == 65535:

                for move in moves_flat:
                    cube.apply_move(move)
                    lookup_ct[coord, get_face(move), get_mod(move)] = get_coord(cube, Coord.CT)
                    curr_level.append(duplicate_cube(cube))
                    cube.apply_move(get_inverse(move))
        states_by_depth.append(curr_level)

        found = len(curr_level)
        print(f"found {found} elements in ct")
        if found == 0:
            break
    if 65535 in lookup_ct:
        print("err in ct")


    

import numpy as np

# Assuming you already have these numpy arrays defined:
# lookup_ms with shape (MAX_MS, 6, 3) and dtype=np.short
# lookup_ef with shape (MAX_EF, 6, 3) and dtype=np.short
# lookup_ct with shape (MAX_CT, 6, 3) and dtype=np.short

def save_lookup_array(array, filename):
    """
    Saves a numpy array of shape (MAX_X, 6, 3) to a flattened binary file
    that can be read by the C++ program.
    """
    # Make sure array has the correct data type
    if array.dtype != np.uint16:
        array = array.astype(np.uint16)
    
    # Get the shape
    max_coord, faces, mods = array.shape
    assert faces == 6 and mods == 3, f"Expected shape (MAX_X, 6, 3), got {array.shape}"
    
    # Flatten the array in the correct order
    # We need to reorder so that the index calculation works:
    # mod = i % 3
    # face = (i//3) % 6
    # coord = (i//3)//6
    flattened = np.zeros(max_coord * 6 * 3, dtype=np.int16)
    
    for coord in range(max_coord):
        for face in range(6):
            for mod in range(3):
                index = mod + (face * 3) + (coord * 6 * 3)
                flattened[index] = array[coord, face, mod]
    
    # Save to binary file
    flattened.tofile(filename)
    
    print(f"Saved lookup table to {filename}, size: {flattened.size} elements, states: {flattened.size/18}, {flattened.nbytes} bytes")
"""
gen_lookups()

# Save all three lookup tables
save_lookup_array(lookup_ef, "ef_lookup")
save_lookup_array(lookup_ct, "ct_lookup")
save_lookup_array(lookup_ms, "ms_lookup")

"""

a = RCube()
print(get_coord(a, Coord.MSP))

for i in range(1000):
    a.apply_move([L,R,Lp,Rp,D2,F2,B2][randint(0,6)])
    print(f"coord : {get_coord(a, Coord.MSP)}")

lookup_cp = np.full((MAX_CP,6,3),65535, dtype=np.uint16)
lookup_ep = np.full((MAX_CP,6,3),65535, dtype=np.uint16)
lookup_msp = np.full((MAX_MSP,6,3),65535, dtype=np.uint16)

#gen_lookup([L,R,Lp,Rp,D2,F2,B2], Coord.EPM, lookup_ep)
#gen_lookup([L,R,Lp,Rp,D2,F2,B2], Coord.CP, lookup_cp)
#save_lookup_array(lookup_cp, "cp_lookup")
#save_lookup_array(lookup_ep, "ep_lookup")
gen_lookup([L,R,Lp,Rp,D2,F2,B2], Coord.MSP, lookup_msp)
save_lookup_array(lookup_msp, "msp_lookup")



"""
a = RCube()
print(get_coord(a, Coord.MS))
print(lookup_ms[get_coord(a, Coord.MS),1,0])

for i,move in enumerate([F,R,B,L,U,D]):
    a = RCube()
    print(lookup_ms[get_coord(a, Coord.MS),i,0],end = " ")
    a.apply_move(move)
    print(get_coord(a, Coord.MS))

"""

    









a = RCube()
for i in range(100):
    initial_coord_ms = get_coord(a, Coord.MS)
    initial_coord_ef = get_coord(a, Coord.EF)
    initial_coord_ct = get_coord(a, Coord.CT)

    move = moves_flat[randint(0, 17)]

    a.apply_move(move)

    final_coord_ms = get_coord(a, Coord.MS)
    final_coord_ef = get_coord(a, Coord.EF)
    final_coord_ct = get_coord(a, Coord.CT)

    assert final_coord_ms == lookup_ms[initial_coord_ms, get_face(move), get_mod(move)]
    assert final_coord_ef == lookup_ef[initial_coord_ef, get_face(move), get_mod(move)]
    assert final_coord_ct == lookup_ct[initial_coord_ct, get_face(move), get_mod(move)]


                





    