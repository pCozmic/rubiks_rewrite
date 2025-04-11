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



move_names = ["F R B L U D".split(" "),"F2 R2 B2 L2 U2 D2".split(" "),"Fp Rp Bp Lp Up Dp".split(" ")]
allowed_moves_onetwo = [F,R,B,L,D,Fp,Rp,Bp,Lp,Dp]
allowed_moves_cpepm = [R,L,Rp,Lp,F2,B2,D2]
a = RCube()
solved_coord_onetwo = get_coord(a, Coord.ONETWO)
solved_coord_cpepm = get_coord(a, Coord.CPEPM)
dist_onetwo = lambda c : read_distance_at_index("stage_onetwo/stage12", get_coord(c, Coord.ONETWO))
dist_cpepm = lambda c : read_distance_at_index("stage_cpepm/stageCPEPM", get_coord(c, Coord.CPEPM))
solved_onetwo = lambda c : get_coord(c, Coord.ONETWO) == solved_coord_onetwo
solved_cpmepm = lambda c : get_coord(c, Coord.CPEPM) == solved_coord_cpepm

inv = lambda m, n : get_face(n) == get_face(m) and (get_mod(m) == get_mod(get_inverse(m)))

def search(cube, dist, solved, allowed_moves):
    counter = 0
    c = duplicate_cube(cube)
    solution = []
    found  = False
    while not found:
        
        before_dist = dist(c)
        for m in allowed_moves:
            
            c.apply_move(m)
            after_dist = dist(c)

            

            if before_dist == after_dist + 1  or (before_dist == 0 and after_dist == 3):
                
                solution.append(m)
                
                if solved(c):
                    #print([move_names[get_mod(mv)][get_face(mv)] for mv in solution])
                    #print(counter)
                    return solution
                break
            c.apply_move(get_inverse(m))

def search_suboptimal(cube, dist, solved, allowed_moves, i):
    counter = 0
    just_chose = False
    c = duplicate_cube(cube)
    solution = []
    found  = True
    while found:

        found = False
        
        before_dist = dist(c)
        for m in allowed_moves:
            c.apply_move(m)
            after_dist = dist(c)

            if before_dist > after_dist:
                counter += 1
            
            #if we are at the i-th possible nodo point, we use it
            if i == counter:
                if len(solution) == 0:
                    solution.append(m)
                    found = True
                    break
                else:
                    if not inv(m, solution[-1]):
                        solution.append(m)
                        found = True
                        break
                
                    

            if before_dist == after_dist + 1  or (before_dist == 0 and after_dist == 3):
                
                if len(solution) == 0:

                    solution.append(m)
                    found = True
                    
                    if solved(c):
                        #print([move_names[get_mod(mv)][get_face(mv)] for mv in solution])
                        #print(counter)
                        return solution
                    
                    break
                else:

                    if not inv(m, solution[-1]):

                        solution.append(m)
                        found = True
                        
                        if solved(c):
                            #print([move_names[get_mod(mv)][get_face(mv)] for mv in solution])
                            #print(counter)
                            return solution
                        
                        break
            c.apply_move(get_inverse(m))
        if(len(solution)) > 23:
            break

    return []

def is_goal(c):
    if not solved_cpmepm(c):
        return False
    return is_ms_good(c)
    

h = lambda c : len(search(c, dist_cpepm, solved_cpmepm, allowed_moves_cpepm))


def ida_star(c):

    d = duplicate_cube(c)
    bound = h(d)
    path = []

    while 1:
        status, value = dfs_bound(c, 0, bound, path)

        if status:
            return value
        
        if value == 1000:
            return "FAILED"
        
        bound = value

def dfs_bound(c, g_cost, bound, path):


    f_cost = g_cost + h(c)

    if f_cost > bound:
        return False, f_cost
    
    if is_goal(c):
        return True, path
    
    min_exceeding_cost = 1000
    for move in allowed_moves_cpepm:
        new_g_cost = g_cost + 1
        c.apply_move(move)
        path.append(move)
        status, value = dfs_bound(c, new_g_cost, bound, path)

        if status:
            return 1, value
        
        if value < min_exceeding_cost:
            min_exceeding_cost = value

        path.pop()
        c.apply_move(get_inverse(move))
    return False, min_exceeding_cost





    
        
a.apply_moves(U,R,B,F,D2,L,U,D2,R,F,D)
ms = search(a, dist_onetwo, solved_onetwo, allowed_moves_onetwo)
print(ms)
a.apply_moves(*ms)
print(ida_star(a))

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