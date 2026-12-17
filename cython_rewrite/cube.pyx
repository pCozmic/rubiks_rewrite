cdef int edge_cycles[6][4]
cdef int corner_cycles[6][4]
cdef bint flip_edges[6]
cdef bint twist_corners[6]
cdef int corner_twist_increments[6][4]
cdef int middle_slice_edges[4]


# Face.FRONT (index 0)
edge_cycles[<int>Face.FRONT][0] = 0
edge_cycles[<int>Face.FRONT][1] = 4
edge_cycles[<int>Face.FRONT][2] = 8
edge_cycles[<int>Face.FRONT][3] = 5

# Face.RIGHT (index 1)
edge_cycles[<int>Face.RIGHT][0] = 5
edge_cycles[<int>Face.RIGHT][1] = 9
edge_cycles[<int>Face.RIGHT][2] = 6
edge_cycles[<int>Face.RIGHT][3] = 1

# Face.BACK (index 2)
edge_cycles[<int>Face.BACK][0] = 2
edge_cycles[<int>Face.BACK][1] = 6
edge_cycles[<int>Face.BACK][2] = 10
edge_cycles[<int>Face.BACK][3] = 7

# Face.LEFT (index 3)
edge_cycles[<int>Face.LEFT][0] = 3
edge_cycles[<int>Face.LEFT][1] = 7
edge_cycles[<int>Face.LEFT][2] = 11
edge_cycles[<int>Face.LEFT][3] = 4

# Face.UP (index 4)
edge_cycles[<int>Face.UP][0] = 3
edge_cycles[<int>Face.UP][1] = 0
edge_cycles[<int>Face.UP][2] = 1
edge_cycles[<int>Face.UP][3] = 2

# Face.DOWN (index 5)
edge_cycles[<int>Face.DOWN][0] = 11
edge_cycles[<int>Face.DOWN][1] = 10
edge_cycles[<int>Face.DOWN][2] = 9
edge_cycles[<int>Face.DOWN][3] = 8

# Face.FRONT (index 0)
corner_cycles[<int>Face.FRONT][0] = 0
corner_cycles[<int>Face.FRONT][1] = 4
corner_cycles[<int>Face.FRONT][2] = 5
corner_cycles[<int>Face.FRONT][3] = 1

# Face.RIGHT (index 1)
corner_cycles[<int>Face.RIGHT][0] = 1
corner_cycles[<int>Face.RIGHT][1] = 5
corner_cycles[<int>Face.RIGHT][2] = 6
corner_cycles[<int>Face.RIGHT][3] = 2

# Face.BACK (index 2)
corner_cycles[<int>Face.BACK][0] = 2
corner_cycles[<int>Face.BACK][1] = 6
corner_cycles[<int>Face.BACK][2] = 7
corner_cycles[<int>Face.BACK][3] = 3

# Face.LEFT (index 3)
corner_cycles[<int>Face.LEFT][0] = 3
corner_cycles[<int>Face.LEFT][1] = 7
corner_cycles[<int>Face.LEFT][2] = 4
corner_cycles[<int>Face.LEFT][3] = 0

# Face.UP (index 4)
corner_cycles[<int>Face.UP][0] = 3
corner_cycles[<int>Face.UP][1] = 0
corner_cycles[<int>Face.UP][2] = 1
corner_cycles[<int>Face.UP][3] = 2

# Face.DOWN (index 5)
corner_cycles[<int>Face.DOWN][0] = 6
corner_cycles[<int>Face.DOWN][1] = 5
corner_cycles[<int>Face.DOWN][2] = 4
corner_cycles[<int>Face.DOWN][3] = 7

flip_edges[<int>Face.FRONT] = 0
flip_edges[<int>Face.RIGHT] = 0 
flip_edges[<int>Face.BACK]  = 0
flip_edges[<int>Face.LEFT]  = 0
flip_edges[<int>Face.UP]    = 1
flip_edges[<int>Face.DOWN]  = 1

twist_corners[<int>Face.FRONT] = 1
twist_corners[<int>Face.RIGHT] = 0
twist_corners[<int>Face.BACK]  = 1
twist_corners[<int>Face.LEFT]  = 0
twist_corners[<int>Face.UP]    = 1
twist_corners[<int>Face.DOWN]  = 1


middle_slice_edges[:] = [0, 2, 8, 10]

cdef class Move:
 

    def __cinit__(self, Face face, Mod mod):
        self.face = face
        self.mod = mod

        self.ce[0] = edge_cycles[<int>face][0]
        self.ce[1] = edge_cycles[<int>face][1]
        self.ce[2] = edge_cycles[<int>face][2]
        self.ce[3] = edge_cycles[<int>face][3]

        self.cc[0] = corner_cycles[<int>face][0]
        self.cc[1] = corner_cycles[<int>face][1]
        self.cc[2] = corner_cycles[<int>face][2]
        self.cc[3] = corner_cycles[<int>face][3]

        self.flips_edges = flip_edges[<int>face]
        self.twists_corners = twist_corners[<int>face]    

    def __repr__(self):
        return str(self.face) + str(self.mod)

    cpdef apply_to(self, RCube r):

        #flipping edges
        cdef unsigned char temp

        
        if self.mod == Mod.DOUBLE:
            #no need to flip edges.
            #or to reorient corners

            #looking at the actual action of a double move on edges, it just flips opposing ones

            
            temp = r.edge_perm[self.ce[0]]
            r.edge_perm[self.ce[0]] = r.edge_perm[self.ce[2]]
            r.edge_perm[self.ce[2]] = temp
            temp = r.edge_perm[self.ce[1]]
            r.edge_perm[self.ce[1]] = r.edge_perm[self.ce[3]]
            r.edge_perm[self.ce[3]] = temp

            #permuting corners
            temp = r.corner_perm[self.cc[0]]
            r.corner_perm[self.cc[0]] = r.corner_perm[self.cc[2]]
            r.corner_perm[self.cc[2]] = temp
            temp = r.corner_perm[self.cc[1]]
            r.corner_perm[self.cc[1]] = r.corner_perm[self.cc[3]]
            r.corner_perm[self.cc[3]] = temp

            #permuting edge flip
            temp = r.edge_flip[self.ce[0]]
            r.edge_flip[self.ce[0]] = r.edge_flip[self.ce[2]]
            r.edge_flip[self.ce[2]] = temp
            temp = r.edge_flip[self.ce[1]]
            r.edge_flip[self.ce[1]] = r.edge_flip[self.ce[3]]
            r.edge_flip[self.ce[3]] = temp

            #permuting corner twist
            temp = r.corner_twist[self.cc[0]]
            r.corner_twist[self.cc[0]] = r.corner_twist[self.cc[2]]
            r.corner_twist[self.cc[2]] = temp
            temp = r.corner_twist[self.cc[1]]
            r.corner_twist[self.cc[1]] = r.corner_twist[self.cc[3]]
            r.corner_twist[self.cc[3]] = temp

            return


        if self.mod == Mod.NORMAL:

            #cycle edges
            temp = r.edge_perm[self.ce[0]]
            r.edge_perm[self.ce[0]] = r.edge_perm[self.ce[1]]
            r.edge_perm[self.ce[1]] = r.edge_perm[self.ce[2]]
            r.edge_perm[self.ce[2]] = r.edge_perm[self.ce[3]]
            r.edge_perm[self.ce[3]] = temp

            #cycle edge flip
            temp = r.edge_flip[self.ce[0]]
            r.edge_flip[self.ce[0]] = r.edge_flip[self.ce[1]]
            r.edge_flip[self.ce[1]] = r.edge_flip[self.ce[2]]
            r.edge_flip[self.ce[2]] = r.edge_flip[self.ce[3]]
            r.edge_flip[self.ce[3]] = temp

            #cycle corners
            temp = r.corner_perm[self.cc[0]]
            r.corner_perm[self.cc[0]] = r.corner_perm[self.cc[1]]
            r.corner_perm[self.cc[1]] = r.corner_perm[self.cc[2]]
            r.corner_perm[self.cc[2]] = r.corner_perm[self.cc[3]]
            r.corner_perm[self.cc[3]] = temp

            #cycle corner twist
            temp = r.corner_twist[self.cc[0]]
            r.corner_twist[self.cc[0]] = r.corner_twist[self.cc[1]]
            r.corner_twist[self.cc[1]] = r.corner_twist[self.cc[2]]
            r.corner_twist[self.cc[2]] = r.corner_twist[self.cc[3]]
            r.corner_twist[self.cc[3]] = temp

        elif self.mod == Mod.INVERSE:


            #cycle edges
            temp = r.edge_perm[self.ce[3]]
            r.edge_perm[self.ce[3]] = r.edge_perm[self.ce[2]]
            r.edge_perm[self.ce[2]] = r.edge_perm[self.ce[1]]
            r.edge_perm[self.ce[1]] = r.edge_perm[self.ce[0]]
            r.edge_perm[self.ce[0]] = temp

            #cycle edge flip
            temp = r.edge_flip[self.ce[3]]
            r.edge_flip[self.ce[3]] = r.edge_flip[self.ce[2]]
            r.edge_flip[self.ce[2]] = r.edge_flip[self.ce[1]]
            r.edge_flip[self.ce[1]] = r.edge_flip[self.ce[0]]
            r.edge_flip[self.ce[0]] = temp

            #cycle corners
            temp = r.corner_perm[self.cc[3]]
            r.corner_perm[self.cc[3]] = r.corner_perm[self.cc[2]]
            r.corner_perm[self.cc[2]] = r.corner_perm[self.cc[1]]
            r.corner_perm[self.cc[1]] = r.corner_perm[self.cc[0]]
            r.corner_perm[self.cc[0]] = temp

            #cycle corner twist
            temp = r.corner_twist[self.cc[3]]
            r.corner_twist[self.cc[3]] = r.corner_twist[self.cc[2]]
            r.corner_twist[self.cc[2]] = r.corner_twist[self.cc[1]]
            r.corner_twist[self.cc[1]] = r.corner_twist[self.cc[0]]
            r.corner_twist[self.cc[0]] = temp



        if self.flips_edges:
            r.edge_flip[self.ce[0]] ^= 1
            r.edge_flip[self.ce[1]] ^= 1
            r.edge_flip[self.ce[2]] ^= 1
            r.edge_flip[self.ce[3]] ^= 1

        if self.twists_corners:
            
            r.corner_twist[self.cc[0]] += 1
            r.corner_twist[self.cc[0]] %= 3

            r.corner_twist[self.cc[1]] += 2
            r.corner_twist[self.cc[1]] %= 3

            r.corner_twist[self.cc[2]] += 1
            r.corner_twist[self.cc[2]] %= 3

            r.corner_twist[self.cc[3]] += 2
            r.corner_twist[self.cc[3]] %= 3


cdef class RCube:


    def __cinit__(self):
        cdef unsigned char i
        for i in range(12):
            self.edge_perm[i] = i
            self.edge_flip[i] = 0
        for i in range(8):
            self.corner_perm[i] = i
            self.corner_twist[i] = 0

    cpdef apply_move(self, Move m):
        m.apply_to(self)

    def apply_moves(self, *args):
        for i in args:
            self.apply_move(i)

    def __repr__(self):

        """

        stickers = ["\033[91m\u25AA\033[0m", "\033[92m\u25AA\033[0m", "\033[38;5;208m\u25AA\033[0m", "\033[94m\u25AA\033[0m", "\033[93m\u25AA\033[0m", "\033[97m\u25AA\033[0m"]


        edge_colors = [[Face.FRONT,Face.UP ],
                        [Face.RIGHT,Face.UP ],
                        [Face.BACK,Face.UP ],
                        [Face.LEFT,Face.UP ],
                        [Face.LEFT,Face.FRONT,],
                        [Face.RIGHT,Face.FRONT,],
                        [Face.RIGHT,Face.BACK, ],
                        [Face.LEFT,Face.BACK, ],
                        [Face.FRONT,Face.DOWN,],
                        [Face.RIGHT,Face.DOWN,],
                        [Face.BACK,Face.DOWN,],
                        [Face.LEFT,Face.DOWN,]]
        
        edge_positions1 = [[4, 2, 1],[4,1,2],[4,0,1],[4,1,0],
                            [0, 1,0],[0, 1, 2], [2,1,0], [2,1,2],
                            [5, 0, 1], [5,1,2], [5, 2,1], [5, 1, 0]]
        edge_positions2 = [[0,0,1],[1,0,1],[2,0,1],[3,0,1],
                            [3,1,2],[1,1,0],[1,1,2],[3,1,0],
                            [0,2,1],[1,2,1],[2,2,1],[3,2,1]]

        edge_positions_str = ["001 421", "101 412", "", "",
                              "", "", "", "",
                              "", "", "", ""]



        corner_colors = [[Face.LEFT, Face.FRONT, Face.UP],
                         [Face.RIGHT, Face.UP, Face.FRONT],
                         [Face.RIGHT, Face.BACK, Face.UP],
                         [Face.LEFT, Face.UP, Face.BACK],
                         [Face.LEFT, Face.DOWN, Face.FRONT],
                         [Face.RIGHT, Face.FRONT, Face.DOWN],
                         [Face.RIGHT, Face.DOWN, Face.BACK],
                         [Face.LEFT, Face.BACK, Face.DOWN]]


        corner_positions_str = ["302 000 420", "100 422 002", "102 200 402", "300 400 202",
                            "322 500 020", "120 022 502", "122 522 220", "320 222 520" ]

        corner_positions = []
        for pos in corner_positions_str:
            curr_pos = []
            for facelet in pos.split(" "):
                curr_pos.append([int(ch)  for ch in list(facelet) ])
            corner_positions.append(curr_pos)

        #place the corners
        a = [[[" " for k in range(3)] for j in range(3)] for i in range(6)]
        sres = ""


        #process the corners
        print(corner_positions)
        for l in range(8):

            twist = self.corner_twist[l]
            ind = corner_positions[l]

            for i in range(3):

                j = (i + twist)%3

                a[ind[i][0]][ind[i][1]][ind[i][2]] = stickers[corner_colors[self.corner_perm[l]][j]]



        


        for i in range(3):
            sres += "   "
            
            for j in range(3):
                sres += a[4][i][j]
            sres += "\n"

        for i in range(3):
            for face in range(4):
                for j in range(3):
                    sres += a[(face+3)%4][i][j]
            sres += "\n"

        
            
        for i in range(3):
            sres += "   "
            
            for j in range(3):
                sres += a[5][i][j]
            sres += "\n"

            

        """





        
        edge_flip_list = [self.edge_flip[i] for i in range(12)]
        edge_perm_list = [self.edge_perm[i] for i in range(12)]
        corner_perm_list = [self.corner_perm[i] for i in range(8)]
        corner_twist_list = [self.corner_twist[i] for i in range(8)]
        return f"RCube(ep={edge_perm_list}, ef={edge_flip_list}, cp={corner_perm_list}, ct={corner_twist_list})"
    
    def __eq__(self, RCube other):
        for i in range(12):
            if self.edge_perm[i] != other.edge_perm[i]:
                return False
            if self.edge_flip[i] != other.edge_flip[i]:
                return False
        for i in range(8):
            if self.corner_perm[i] != other.corner_perm[i]:
                return False
            if self.corner_twist[i] != other.corner_twist[i]:
                return False
        return True



cpdef duplicate_cube(RCube r):
    cdef RCube res = RCube()
    res.edge_perm = r.edge_perm[:]
    res.edge_flip = r.edge_flip[:]
    res.corner_perm = r.corner_perm[:]
    res.corner_twist = r.corner_twist[:]
    return res








# Create all 18 standard moves
# F, F2, F', R, R2, R', etc.
F = Move(Face.FRONT, Mod.NORMAL)
F2 = Move(Face.FRONT, Mod.DOUBLE)
Fp = Move(Face.FRONT, Mod.INVERSE)  

R = Move(Face.RIGHT, Mod.NORMAL)
R2 = Move(Face.RIGHT, Mod.DOUBLE)
Rp = Move(Face.RIGHT, Mod.INVERSE) 

B = Move(Face.BACK, Mod.NORMAL)
B2 = Move(Face.BACK, Mod.DOUBLE)
Bp= Move(Face.BACK, Mod.INVERSE)  

L = Move(Face.LEFT, Mod.NORMAL)
L2 = Move(Face.LEFT, Mod.DOUBLE)
Lp = Move(Face.LEFT, Mod.INVERSE)

U = Move(Face.UP, Mod.NORMAL)
U2 = Move(Face.UP, Mod.DOUBLE)
Up = Move(Face.UP, Mod.INVERSE)

D = Move(Face.DOWN, Mod.NORMAL)
D2 = Move(Face.DOWN, Mod.DOUBLE)
Dp = Move(Face.DOWN, Mod.INVERSE)  


cpdef unsigned short get_face(Move m):
    return m.face

cpdef unsigned short get_mod(Move m):
    return m.mod





cpdef get_inverse(Move m):
    if m.mod == Mod.DOUBLE:
        return m
    if m == F:
        return Fp
    if m == R:
        return Rp
    if m == B:
        return Bp
    if m == L:
        return Lp
    if m == U:
        return Up
    if m == D:
        return Dp

    if m == Fp:
        return F
    if m == Rp:
        return R
    if m == Bp:
        return B
    if m == Lp:
        return L
    if m == Up:
        return U
    if m == Dp:
        return D


moves = [[F,R,B,L,U,D],[F2,R2,B2,L2,U2,D2],[Fp,Rp,Bp,Lp,Up,Dp]]
moves_flat = [F,R,B,L,U,D,F2,R2,B2,L2,U2,D2,Fp,Rp,Bp,Lp,Up,Dp]