from cube import RCube, get_face, get_mod, Face, get_inverse, F,R,B,L,U,D,F2,R2,B2,L2,U2,D2,Fp,Rp,Bp,Lp,Up,Dp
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


if __name__ == "__main__":
    filename = "stage_onetwo/stage12"
    moves_flat = [R2,B2,L2,D2,F2,F,R,B,L,D,Fp,Rp,Bp,Lp,Dp]

    move_names = ["F R B L U D".split(" "),"F2 R2 B2 L2 U2 D2".split(" "),"Fp Rp Bp Lp Up Dp".split(" ")]
    print(move_names)
    dist = lambda ind : read_distance_at_index(filename, ind)
    a = RCube()
    solved_coord = get_coord(a, Coord.ONETWO)

    a.apply_moves(U,R,F,D)

    a.apply_moves(F2,L)
    print( get_coord(a, Coord.ONETWO))
    print(get_coord(a, Coord.EF),get_coord(a, Coord.CT),get_coord(a, Coord.MS))

    sol_faces = [1000]

    for i in range(16):

        found = False
        for move in moves_flat:

            
            before_dist = dist( get_coord(a, Coord.ONETWO))
            print(move)
            a.apply_move(move)
            after_dist = dist( get_coord(a, Coord.ONETWO))
            a.apply_move(get_inverse(move))
            if (before_dist > after_dist and abs(before_dist-after_dist)<3) or (before_dist == 0 and after_dist == 3):
                if(sol_faces[-1] != get_face(move)):
                    print(move_names[get_mod(move)][get_face(move)])
                    a.apply_move(move)
                    found = True
                    break
        if(get_coord(a, Coord.ONETWO) == solved_coord):
            print("found")
            print(get_coord(a, Coord.EF),get_coord(a, Coord.CT),get_coord(a, Coord.MS))

        if not found:

            print("failed")
            for move in moves_flat:

                before_dist = dist( get_coord(a, Coord.ONETWO))
                a.apply_move(move)
                after_dist = dist( get_coord(a, Coord.ONETWO))
                a.apply_move(get_inverse(move))
                #print(before_dist, after_dist)

            raise Exception("Failed to solve cube")




