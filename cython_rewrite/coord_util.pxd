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
    EPM = 8
    CPEPM = 9
    MSP = 10
    THREEFOUR = 11



cpdef long long int get_coord(RCube r, Coord c)
cpdef int is_ms_good(RCube r)
cdef unsigned int rank_permutation_8(const unsigned char[8] perm)
cdef unsigned int rank_permutation_12(const unsigned char[12] perm)
cdef unsigned int rank_permutation_7(const unsigned char[7] perm)
cdef unsigned int rank_permutation_4(const unsigned char[4] perm)



