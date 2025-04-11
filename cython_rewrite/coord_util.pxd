from cube cimport RCube, Move, middle_slice_edges

cpdef enum Coord:
    EF = 0
    CT = 1
    MS = 2
    ONETWO = 3
    TWO = 4
    EP = 5
    CP = 6
    EPB = 7



cpdef long long int get_coord(RCube r, Coord c)
cdef unsigned int rank_permutation_8(const unsigned char[8] perm)
cdef unsigned int rank_permutation_12(const unsigned char[12] perm)
cdef unsigned int rank_permutation_7(const unsigned char[7] perm)


