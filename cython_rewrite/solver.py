from cube import RCube, get_face, get_mod, get_inverse, F,R,B,L,U,D,F2,R2,B2,L2,U2,D2,Fp,Rp,Bp,Lp,Up,Dp, duplicate_cube
from coord_util import get_coord, Coord

def read_distance_at_index(filename, index):

    byte_index = index // 4
    bit_position = (index % 4) * 2
    
    
    with open(filename, 'rb') as file:
        

        file.seek(byte_index)

        byte = file.read(1)
        
        if not byte:
            raise IndexError(f"Index {index} is out of range")
        
        byte_value = ord(byte)
        # Extract the 2-bit value using bit shifting and masking
        value = (byte_value >> bit_position) & 0x03
        
        return value
            

move_names = ["F R B L U D".split(" "),"F2 R2 B2 L2 U2 D2".split(" "),"Fp Rp Bp Lp Up Dp".split(" ")]
move_names_sequence = lambda ms : " ".join([move_names[get_mod(m)][get_face(m)] for m in ms])
allowed_moves_onetwo = [F,R,B,L,D,Fp,Rp,Bp,Lp,Dp]
allowed_moves_cpepm = [R,L,Rp,Lp,F2,B2,D2]
solved_cube = RCube()
solved_coord_onetwo = get_coord(solved_cube, Coord.ONETWO)
solved_coord_threefour = get_coord(solved_cube, Coord.THREEFOUR)
dist_onetwo = lambda c : read_distance_at_index("stage_onetwo/stage12", get_coord(c, Coord.ONETWO))
dist_threefour = lambda c : read_distance_at_index("stage_threefour/stage34", get_coord(c, Coord.THREEFOUR))
solved_onetwo = lambda c : get_coord(c, Coord.ONETWO) == solved_coord_onetwo
solved_threefour = lambda c : get_coord(c, Coord.THREEFOUR) == solved_coord_threefour

def search(cube, dist, solved, allowed_moves):
    #counter = 0
    c = duplicate_cube(cube)
    solution = []
    while not solved(c):


        
        before_dist = dist(c)

        possible_paths = []
        for m in allowed_moves:

            c.apply_move(m)
            after_dist = dist(c)


            if before_dist == after_dist + 1  or (before_dist == 0 and after_dist == 3):
                possible_paths.append(m)
            c.apply_move(get_inverse(m))

        
        #print(len(possible_paths))
        if len(possible_paths) == 0:

            raise Exception("no paths. this should not happen")
  

        m = possible_paths[0] #we choose the first move but we could also explore each possibility because branching is very small
        c.apply_move(m)
        #print(before_dist)
   
        solution.append(m)

        #print(move_names[get_mod(m)][get_face(m)])
        
 
    return solution        


#preliminary version that just solves a scramble
#returns a move sequence
def solve(scramble):


    a = duplicate_cube(scramble)
    ms1 = search(a, dist_onetwo, solved_onetwo, allowed_moves_onetwo)
    a.apply_moves(*ms1)

    ms2 = search(a, dist_threefour, solved_threefour, allowed_moves_cpepm)
    best_moves = ms1 + ms2

    return best_moves
    
        
if __name__ == "__main__":
    solved_cube = RCube()
    solved_cube.apply_moves(Rp, U2, B, Lp, F, Up, B, D, F, U, Dp, L, D2, Fp, R, Bp, D, Fp, Up, Bp, U, Dp)
    print(move_names_sequence(solve(solved_cube)))


