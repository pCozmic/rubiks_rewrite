from math import comb as combinations

cdef int MAX_MS = 495
cdef int MAX_CT = 2187
cdef int MAX_EF = 2048
from libc.stdint cimport int64_t


cpdef long long int get_coord(RCube r, Coord c):
    if c == Coord.EF:
        return get_EF_coord(r)
    elif c == Coord.MS:
        return get_MS_coord(r)
    elif c == Coord.CT:
        return get_CT_coord(r)
    elif c == Coord.ONETWO:
        return get_ONETWO_coord(r)
    elif c == Coord.TWO:
        return get_TWO_coord(r)


cdef int get_EF_coord(RCube r):
    cdef int res = 0
    for i in range(11):
        res += r.edge_flip[i] * (2 ** i)
    return res


cdef int get_MS_coord(RCube r):
    cdef unsigned char indices[4]
    cdef int res = 0
    cdef int curr_index = 0
    for i in range(12):
        if r.edge_perm[i] == middle_slice_edges[0]:
            indices[curr_index] = i
            curr_index += 1
        if r.edge_perm[i] == middle_slice_edges[1]:
            indices[curr_index] = i
            curr_index += 1
        if r.edge_perm[i] == middle_slice_edges[2]:
            indices[curr_index] = i
            curr_index += 1
        if r.edge_perm[i] == middle_slice_edges[3]:
            indices[curr_index] = i
            curr_index += 1
    #indices needs to be sorted now
    return combination_to_index(indices)

cdef long long int get_ONETWO_coord(RCube r):
    cdef int64_t ef = get_coord(r,Coord.EF)
    cdef int64_t ct = get_coord(r,Coord.CT)
    cdef int64_t ms = get_coord(r,Coord.MS)

    cdef int64_t res = ef * MAX_CT * MAX_MS + ct * MAX_MS + ms
    return res

cdef long get_TWO_coord(RCube r):
    cdef int ct = get_coord(r,Coord.CT)
    cdef int ms = get_coord(r,Coord.MS)
    
    cdef long res = ms * MAX_CT + ct

    return res

cdef int get_CT_coord(RCube r):
    cdef int res = 0
    for i in range(7):
        res += r.corner_twist[i] * (3 ** i)
    return res


cdef int combination_to_index(unsigned char combo[4]):
   
    cdef unsigned char c0, c1, c2, c3
    c0 = combo[0]
    c1 = combo[1]
    c2 = combo[2]
    c3 = combo[3]

    cdef int index = 0

    index += combinations(c3, 4)
    index += combinations(c2, 3)
    index += combinations(c1, 2)
    index += combinations(c0, 1)

    return index
