from cube import RCube, get_face, get_mod, Face, get_inverse, F,R,B,L,U,D,F2,R2,B2,L2,U2,D2,Fp,Rp,Bp,Lp,Up,Dp, duplicate_cube
from coord_util import get_coord, Coord

import time



        

    #if(get_coord(a, Coord.ONETWO) != solved_coord












def read_distance_at_index(filename, index):

    byte_index = index // 4
    
    bit_position = (index % 4) * 2
    
    try:
        with open(filename, 'rb') as file:
            # Seek to the correct byte
            file.seek(byte_index)
            
            # Read the byte
            byte = file.read(1)
            
            # Check if we reached EOF
            if not byte:
                raise IndexError(f"Index {index} is out of range")
            
            # Convert byte to integer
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


if __name__ == "__mai3422n__":
    filename = "stage_onetwo/stage12"
    moves_flat = [F,R,B,L,D,Fp,Rp,Bp,Lp,Dp]

    move_names = ["F R B L U D".split(" "),"F2 R2 B2 L2 U2 D2".split(" "),"Fp Rp Bp Lp Up Dp".split(" ")]
    print(move_names)
    dist = lambda ind : read_distance_at_index(filename, ind)
    a = RCube()
    solved_coord = get_coord(a, Coord.ONETWO)

    
    for move in [F,R,B,U]:
        a.apply_move(move)
        print("dist: " ,dist(get_coord(a, Coord.ONETWO)))

    res =get_coord(a, Coord.ONETWO)
    print(get_coord(a, Coord.EF),get_coord(a, Coord.CT),get_coord(a, Coord.MS))

    last_face = 1000
    last_mod = 1000
    while  get_coord(a, Coord.ONETWO) != solved_coord:

        found = False
        for move in moves_flat:

            
            before_dist = dist( get_coord(a, Coord.ONETWO))
            a.apply_move(move)
            after_dist = dist( get_coord(a, Coord.ONETWO))
            a.apply_move(get_inverse(move))
            if before_dist > after_dist or (before_dist == 0 and after_dist == 3):
                if not (last_face == get_face(get_inverse(move)) and last_mod == get_mod(get_inverse(move))):

                    print(before_dist, after_dist)
                    print("m: ", move_names[get_mod(move)][get_face(move)])
                    a.apply_move(move)
                    found = True
                    last_face = get_face(move)
                    last_mod = get_mod(move)
                    break
        if(get_coord(a, Coord.ONETWO) == solved_coord):
            print("found")
            print(a)
            print(get_coord(a, Coord.EF),get_coord(a, Coord.CT),get_coord(a, Coord.MS))
            break
        if not found:

            print("failed")
            for move in moves_flat:

                before_dist = dist( get_coord(a, Coord.ONETWO))
                a.apply_move(move)
                after_dist = dist( get_coord(a, Coord.ONETWO))
                a.apply_move(get_inverse(move))
                print(before_dist, after_dist)
            
            for move in [F2, R2, B2, L2, D2]:
                before_dist = dist( get_coord(a, Coord.ONETWO))
                a.apply_move(move)
                after_dist = dist( get_coord(a, Coord.ONETWO))
                a.apply_move(get_inverse(move))
                print(f"move: {move_names[get_mod(move)][get_face(move)]}", before_dist, after_dist)

            raise Exception("Failed to solve cube")
filename = "stage_onetwo/stage12"
move_names = ["F R B L U D".split(" "),"F2 R2 B2 L2 U2 D2".split(" "),"Fp Rp Bp Lp Up Dp".split(" ")]
moves_flat = [F,R,B,L,D,Fp,Rp,Bp,Lp,Dp]
a = RCube()
solved_coord = get_coord(a, Coord.ONETWO)
dist = lambda c : read_distance_at_index(filename, get_coord(c, Coord.ONETWO))
solved = lambda c : get_coord(c, Coord.ONETWO) == solved_coord
inv = lambda m, n : get_face(m) == get_face(n) and get_mod(m) == get_mod(get_inverse(n))

def search(c):

    states_by_depth = [[[]]]

    for i in range(16):
        curr_depth = []
        print(f"depth {i}")
        for ms in states_by_depth[-1]:

            

            for move in ms:
                c.apply_move(move)
            
            for move in moves_flat:
                before_dist = dist(c)
                c.apply_move(move)
                after_dist = dist(c)

                if after_dist < before_dist or (before_dist == 0 and after_dist == 3):
                    if len(ms) != 0:

                        if not inv(move, ms[-1]):
                            new_ms = list(ms)
                            new_ms.append(move)
                            curr_depth.append(new_ms)
                    
                            if solved(c):
                                print([move_names[get_mod(mv)][get_face(mv)]for mv in ms])
                                raise Exception()
                    if len(ms) == 0:
                        new_ms = list(ms)
                        new_ms.append(move)
                        curr_depth.append(new_ms)
                
                        if solved(c):
                            print([move_names[get_mod(mv)][get_face(mv)]for mv in ms])
                            raise Exception()

                c.apply_move(get_inverse(move))
    
            for move in ms[::-1]:
                c.apply_move(get_inverse(move))
        states_by_depth.append(curr_depth)
a.apply_moves(F,R,B,U)
search(a)