from enum import Enum
from utils import cycle
from cube_constants import Face, Mod, edge_cycles, flip_edges, corner_cycles, corner_twist_increments



class Move:
    
    def __init__(self, face : Face, mod : Mod):

        self.face = face
        self.mod = mod
        self.to_cycle_edges = edge_cycles[face]
        self.to_cycle_corners = corner_cycles[face]

        self.flips_edges = flip_edges[face]
        self.corner_twist_increments = corner_twist_increments[face]

    def apply_to(self, cube):

        for i in range(self.mod.value + 1):

            #the first step is just cycling edges and corners
            cycle(cube.edge_perm, self.to_cycle_edges)
            cycle(cube.corner_perm, self.to_cycle_corners)

            #now we cycle their orientations
            cycle(cube.edge_ori, self.to_cycle_edges)
            cycle(cube.corner_ori, self.to_cycle_corners)

            #then reorient edges
            if self.flips_edges:
                for index in self.to_cycle_edges:
                    cube.edge_ori[index] = 1 if cube.edge_ori[index] == 0 else 0

            #then rotate corners
            for i, increment in enumerate(self.corner_twist_increments):
                cube.corner_ori[self.to_cycle_corners[i]] = (cube.corner_ori[self.to_cycle_corners[i]] + increment) % 3
            



            #TODO this is ugly

        
        


        
        
    
    def __str__(self):
        pass
        #this needs some very tedious work to get right
        

class RCube:
    ##the 

    def __init__(self):
        self.edge_ori : list = [0 for i in range(12)]
        self.corner_ori : list = [0 for i in range(8)]
        self.edge_perm : list = list(range(12))
        self.corner_perm : list = list(range(8))

    def is_solved(self):
        pass

    def apply_move(self, m : Move):

        m.apply_to(self)
    
    def apply_moves(self, *args):
        for m in args:
            self.apply_move(m)

    def __repr__(self):
        return "eo: " + str(self.edge_ori) + " ct: " + str(self.corner_ori) + " ep: " + str(self.edge_perm) + " cp: " + str(self.corner_perm)



F = Move(Face.FRONT, Mod.NORMAL)
R = Move(Face.RIGHT, Mod.NORMAL)
B = Move(Face.BACK, Mod.NORMAL)
L = Move(Face.LEFT, Mod.NORMAL)
U = Move(Face.UP, Mod.NORMAL)
D = Move(Face.DOWN, Mod.NORMAL)

F2 = Move(Face.FRONT, Mod.DOUBLE)
R2 = Move(Face.RIGHT, Mod.DOUBLE)
B2 = Move(Face.BACK, Mod.DOUBLE)
L2 = Move(Face.LEFT, Mod.DOUBLE)
U2 = Move(Face.UP, Mod.DOUBLE)
D2 = Move(Face.DOWN, Mod.DOUBLE)

Fp = Move(Face.FRONT, Mod.INVERSE)
Rp = Move(Face.RIGHT, Mod.INVERSE)
Bp = Move(Face.BACK, Mod.INVERSE)
Lp = Move(Face.LEFT, Mod.INVERSE)
Up = Move(Face.UP, Mod.INVERSE)
Dp = Move(Face.DOWN, Mod.INVERSE)

MOVE_INVERSES = {
    F: Fp, Fp: F, F2: F2,
    R: Rp, Rp: R, R2: R2,
    B: Bp, Bp: B, B2: B2,
    L: Lp, Lp: L, L2: L2,
    U: Up, Up: U, U2: U2,
    D: Dp, Dp: D, D2: D2,
}

def inverse(m : Move):
    return MOVE_INVERSES[m]

if __name__ == "__main__":
    c = RCube()
    c.apply_moves(F, D, R2, Lp)

    from stage_util import get_stage_coord, Stage
    get_stage_coord(Stage.TWO, c)
