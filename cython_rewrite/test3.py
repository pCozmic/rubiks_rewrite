import numpy as np
from cube import RCube, L,Lp,R,Rp,U2,F2,D2,B2,duplicate_cube,get_inverse
from coord_util import Coord, get_coord
from math import factorial as f



cp = lambda c : get_coord(c, Coord.CP)
ep = lambda c : get_coord(c, Coord.EP)
ct = lambda c : get_coord(c, Coord.CT)
ef = lambda c : get_coord(c, Coord.EF)
epb = lambda c : get_coord(c, Coord.EPB)

moves = [D2,R,Rp]
def is_in(l, c):
    for c2 in l:
        a = cp(c) == cp(c2) and ef(c) == ef(c2) and ct(c) == ct(c2) and ep(c) == ep(c2)
        if a:
            return True
    return False
found = np.zeros(shape = (f(8), f(7)), dtype = bool)
by_depth = [[RCube()]]
for i in range(40):

    curr_depth = []

    for c in by_depth[-1]:

        for move in moves:
            
            c.apply_move(move)
            

            if not found[cp(c), epb(c)]:
                c2 = duplicate_cube(c)
                curr_depth.append(c2)
                found[cp(c), epb(c)] = True
            c.apply_move(get_inverse(move))
    by_depth.append(curr_depth)

    print(f"found {len(by_depth[-1])} elements at depth {i}")
    
print(len(all)+1)



