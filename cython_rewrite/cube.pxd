cpdef enum Face:
    FRONT = 0
    RIGHT = 1
    BACK = 2
    LEFT = 3
    UP = 4
    DOWN = 5

cpdef enum Mod:
    NORMAL = 0
    DOUBLE = 1
    INVERSE = 2

cdef unsigned char middle_slice_edges[4]

cdef class Move:
    cdef Face face
    cdef Mod mod
    cdef unsigned char ce[4]
    cdef unsigned char cc[4]
    cdef bint flips_edges
    cdef bint twists_corners
    cdef unsigned char corner_twist_increments[4]

    cpdef apply_to(self, RCube r)


cdef class RCube:
    cdef unsigned char edge_perm[12]
    cdef unsigned char corner_perm[8]
    cdef unsigned char edge_flip[12]
    cdef unsigned char corner_twist[8]

    cpdef apply_move(self, Move m)

cpdef duplicate_cube(RCube r)