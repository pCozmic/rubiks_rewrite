from random import randint
from cube import RCube, get_face, get_mod, Face, get_inverse, F,R,B,L,U,D,F2,R2,B2,L2,U2,D2,Fp,Rp,Bp,Lp,Up,Dp, duplicate_cube
from coord_util import get_coord, Coord

import time

def read_distance_at_index(filename, index):

    byte_index = index // 4
    bit_position = (index % 4) * 2
    
    try:
        with open(filename, 'rb') as file:
            

            file.seek(byte_index)

            byte = file.read(1)
            
            if not byte:
                raise IndexError(f"Index {index} is out of range")
            
            byte_value = ord(byte)
            # Extract the 2-bit value using bit shifting and masking
            value = (byte_value >> bit_position) & 0x03
            
            return value
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return None
    except Exception as e:
        print(f"Error reading from file: {e}")
        return None

move_names = ["F R B L U D".split(" "),"F2 R2 B2 L2 U2 D2".split(" "),"Fp Rp Bp Lp Up Dp".split(" ")]
allowed_moves_onetwo = [F,R,B,L,D,Fp,Rp,Bp,Lp,Dp]
dist_onetwo = lambda c : read_distance_at_index("stage_onetwo/stage12", get_coord(c, Coord.ONETWO))
solved_onetwo = lambda c : get_coord(c, Coord.ONETWO) == solved_coord_onetwo



def to_coords(c):

    return (get_coord(c, Coord.EF), get_coord(c, Coord.CT), get_coord(c, Coord.EP), get_coord(c, Coord.CP))
def branch(a):

    b = duplicate_cube(a)

    states_by_depth = []

    states_by_depth.append([b])
    states_added = 1



    while states_added != 0:
        states_added = 0
        states_by_depth.append([])
        for state in states_by_depth[-2]:
            #maybe this is stupid TODO
            cube = duplicate_cube(state)
             #todo this doesnt exist
            for move in allowed_moves_onetwo:
                before_dist = dist_onetwo(cube)
                cube.apply_move(move)
                after_dist = dist_onetwo(cube)
                
                #if we havent found this yet, add it
                if after_dist <= before_dist or (after_dist == 3 and before_dist == 0):
                    already_have = False
                    for s in states_by_depth[-2]:
                        if to_coords(cube) == to_coords(s):
                            already_have = True
                    if len(states_by_depth) > 2:
                        for s in states_by_depth[-2]:
                            if to_coords(cube) == to_coords(s):
                                already_have = True
                    if not already_have:
                        states_by_depth[-1].append(duplicate_cube(cube))
                        states_added += 1

                    
                    
                cube.apply_move(get_inverse(move))
        print(f"Found {states_added} states at depth {len(states_by_depth)-2}")

a = RCube()

for i in range(40):
    a.apply_move(allowed_moves_onetwo[randint(0, len(allowed_moves_onetwo)-1)])

branch(a)