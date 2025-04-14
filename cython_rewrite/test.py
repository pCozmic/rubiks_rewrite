from random import randint
from cube import RCube, get_face, get_mod, Face, get_inverse, F,R,B,L,U,D,F2,R2,B2,L2,U2,D2,Fp,Rp,Bp,Lp,Up,Dp, duplicate_cube
from coord_util import get_coord, Coord, is_ms_good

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


#this function reads the distance from the file at the specified index
#it reads 4 bits at the specified index
#it returns the value as an integer
def read_distance_at_index_full(filename, index):
    byte_index = index // 2
    bit_position = (index % 2) * 4

    try:
        with open(filename, 'rb') as file:
            

            file.seek(byte_index)

            byte = file.read(1)
            
            if not byte:
                raise IndexError(f"Index {index} is out of range")
            
            byte_value = ord(byte)
            # Extract the 4-bit value using bit shifting and masking
            value = (byte_value >> bit_position) & 0x0F
            
            return value
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return None
    except Exception as e:
        print(f"Error reading from file: {e}")
        return None



move_names = ["F R B L U D".split(" "),"F2 R2 B2 L2 U2 D2".split(" "),"Fp Rp Bp Lp Up Dp".split(" ")]
allowed_moves_onetwo = [F,R,B,L,D,Fp,Rp,Bp,Lp,Dp]
allowed_moves_cpepm = [R,L,Rp,Lp,F2,B2,D2]
a = RCube()
solved_coord_onetwo = get_coord(a, Coord.ONETWO)
solved_coord_cpepm = get_coord(a, Coord.CPEPM)
solved_coord_threefour = get_coord(a, Coord.THREEFOUR)
dist_onetwo = lambda c : read_distance_at_index("stage_onetwo/stage12", get_coord(c, Coord.ONETWO))
dist_cpepm = lambda c : read_distance_at_index("stage_cpepm/stageCPEPM", get_coord(c, Coord.CPEPM))
dist_threefour = lambda c : read_distance_at_index("stage_threefour/stage34", get_coord(c, Coord.THREEFOUR))
solved_onetwo = lambda c : get_coord(c, Coord.ONETWO) == solved_coord_onetwo
solved_cpmepm = lambda c : get_coord(c, Coord.CPEPM) == solved_coord_cpepm
solved_threefour = lambda c : get_coord(c, Coord.THREEFOUR) == solved_coord_threefour

inv = lambda m, n : get_face(n) == get_face(m) and (get_mod(m) == get_mod(get_inverse(m)))

def search(cube, dist, solved, allowed_moves):
    counter = 0
    c = duplicate_cube(cube)
    solution = []
    found  = True
    while found:

        found = False
        
        before_dist = dist(c)

        possible_paths = []
        for i, m in enumerate(allowed_moves):

            c.apply_move(m)
            after_dist = dist(c)


            if before_dist == after_dist + 1  or (before_dist == 0 and after_dist == 3):
                possible_paths.append(m)
            c.apply_move(get_inverse(m))

        
        #print("possible paths: ", possible_paths)
        if len(possible_paths) == 0:
            print(c)
            print(get_coord(c, Coord.THREEFOUR))
            for m in allowed_moves:
                c.apply_move(m)
                after_dist = dist(c)
                #print(before_dist, after_dist)
                c.apply_move(get_inverse(m))
            return solution

        m = possible_paths[randint(0, len(possible_paths)-1)]
        c.apply_move(m)
        #print(before_dist)
   
        solution.append(m)
        found = True
        #print(move_names[get_mod(m)][get_face(m)])
        
        if solved(c):
            #print([move_names[get_mod(mv)][get_face(mv)] for mv in solution])
            #print(counter)
            return solution        

def search_suboptimal(cube, dist, solved, allowed_moves, num_suboptimal_moves):
    counter = 0
    c = duplicate_cube(cube)
    solution = []
    found  = True
    while found:

        found = False
        
        before_dist = dist(c)

        possible_paths = []
        possible_suboptimal_paths = []
        for i, m in enumerate(allowed_moves):

            c.apply_move(m)
            after_dist = dist(c)


            if before_dist == after_dist + 1  or (before_dist == 0 and after_dist == 3):
                possible_paths.append(m)
            
            if before_dist + 1 == after_dist:
                possible_suboptimal_paths.append(m)

            c.apply_move(get_inverse(m))
        m = None
        r = randint(0, len(possible_paths) + len(possible_suboptimal_paths) -1)
        if r >= len(possible_paths) and counter < num_suboptimal_moves:
            m = possible_suboptimal_paths[r - len(possible_paths)]
            counter += 1
        else:
            m = possible_paths[randint(0, len(possible_paths)-1)]
        c.apply_move(m)
        #print(before_dist)
   
        solution.append(m)
        found = True
        #print(move_names[get_mod(m)][get_face(m)])
        
        if solved(c):
            #print([move_names[get_mod(mv)][get_face(mv)] for mv in solution])
            #print(counter)
            return solution        


print_moves = lambda moves: print([move_names[get_mod(mv)][get_face(mv)] for mv in moves])
best_moves = []
best_moves_len = 1000
for i in range(100):
    total_length = 0
    a = RCube()
    a.apply_moves(U,R,B,F,D2,L,U,D2,R,F,D,L2)
    ms1 = search_suboptimal(a, dist_onetwo, solved_onetwo, allowed_moves_onetwo, 2)
    a.apply_moves(*ms1)
    total_length += sum([2 if get_mod(move) == 1 else 1 for move in ms1])

    #print_moves(ms)
    ms2 = search(a, dist_threefour, solved_threefour, allowed_moves_cpepm)
    a.apply_moves(*ms2)
    #print_moves(ms)
    total_length += sum([2 if get_mod(move) == 1 else 1 for move in ms2])
    if total_length < best_moves_len:
        best_moves_len = total_length
        print(total_length)
        best_moves = ms1 + ms2

print_moves(best_moves)
    
        
   





"""
a.apply_moves(D,F,Rp,B,Lp,F,B,L,Dp,B,R,B)
print(solved_onetwo(a))

a.apply_moves(F2)

print(dist_threefour(a))
print(get_coord(a, Coord.THREEFOUR))

a.apply_move(L)


print(dist_threefour(a))

print(get_coord(a, Coord.THREEFOUR))

a.apply_moves(B2)

print(dist_threefour(a))

print(get_coord(a, Coord.THREEFOUR))

print("done")
"""

"""
for i in range(20):
    total_moves = 0
    b = duplicate_cube(a)

    sol = []

    ms = search_suboptimal(b, dist_onetwo, solved_onetwo, allowed_moves_onetwo, i)
    total_moves += len(ms)

    if(len(ms)) == 0:
        print(f"no solution for {i}")
        continue

    b.apply_moves(*ms)
    ms = search(b, dist_cpepm, solved_cpmepm, allowed_moves_cpepm)
    total_moves += len(ms)
    b.apply_moves(*ms)

    print(total_moves,get_coord(b, Coord.EP) )
"""

# a.apply_moves(Rp, U2, B, Lp, F, Up, B, D, F, U, Dp, L, D2, Fp, R, Bp, D, Fp, Up, Bp, U, Dp)