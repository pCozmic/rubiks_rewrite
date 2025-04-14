from math import comb as combinations
from math import factorial

cdef int MAX_MS = 495
cdef int MAX_CT = 2187
cdef int MAX_EF = 2048
cdef int MAX_CP = 40320
cdef int MAX_MSPHALF = 12
cdef int MAX_MSP = 24
from libc.stdint cimport int64_t

msp_expand_even = []
msp_expand_odd = []
msp_reduce_even = []
msp_reduce_odd = []

ind = 0
for msp in range(MAX_MSP):

    msp_reduce_even.append(ind)
    if get_permutation_parity(msp,4) == 0:
        msp_expand_even.append(msp)
        ind += 1
    
    

ind = 0
for msp in range(MAX_MSP):

    msp_reduce_odd.append(ind)
    if get_permutation_parity(msp,4) == 1:
        msp_expand_odd.append(msp)
        ind += 1
    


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
    elif c == Coord.EP:
        return rank_permutation_12(r.edge_perm)
    elif c == Coord.CP:
        return rank_permutation_8(r.corner_perm)
    elif c == Coord.EPB:
        return get_EPB_coord(r)
    elif c == Coord.EPM:
        return get_EPM_coord(r)
    elif c == Coord.CPEPM:
        return get_CPEPM_coord(r)
    elif c == Coord.MSP:
        return get_MSP_coord(r)
    elif c == Coord.THREEFOUR:
        return get_THREEFOUR_coord(r)

#todo remove
cpdef int is_ms_good(RCube r):
    if r.edge_perm[0] != 0:
        return False
    if r.edge_perm[2] != 2:
        return False
    if r.edge_perm[8] != 8:
        return False
    if r.edge_perm[10] != 10:
        return False
    return True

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

cdef int get_EPB_coord(RCube r):
    #basically we assume that edges 0,3,2,4,7 are fixed in their position and we return the permutation of the remaining 7 edges
    cdef unsigned char[7] new_edge_perm
    j = 0
    for i in range(12):

        if r.edge_perm[i] == 0 or r.edge_perm[i] == 3 or r.edge_perm[i] == 2 or r.edge_perm[i] == 4 or r.edge_perm[i] == 7:
            j += 1
        else:
            offset = r.edge_perm[i]
            if r.edge_perm[i] == 1:
                offset -= 1
            elif r.edge_perm[i] == 5 or r.edge_perm[i] == 6:
                offset -= 4
            elif r.edge_perm[i] > 7:
                offset -= 5

            
            new_edge_perm[i-j] = offset

        
    

    return rank_permutation_7(new_edge_perm)


cdef int get_MSP_coord(RCube r):
    #basically we assume that edges 1,3,4,5,6,7,9,11 are fixed in their position and we return the permutation of the remaining 4 edges
    cdef unsigned char[4] new_edge_perm
    j = 0
    for i in range(12):

        if r.edge_perm[i] == 1 or r.edge_perm[i] == 3 or r.edge_perm[i] == 4 or r.edge_perm[i] == 5 or r.edge_perm[i] == 6 or r.edge_perm[i] == 7 or r.edge_perm[i] == 9 or r.edge_perm[i] == 11:
            j += 1
        else:
            offset = r.edge_perm[i]
            if r.edge_perm[i] == 0:
                offset -= 0
            elif r.edge_perm[i] == 2:
                offset -= 1
            elif  r.edge_perm[i] == 8:
                offset -= 6
            elif r.edge_perm[i] == 10:
                offset -= 7

            
            new_edge_perm[i-j] = offset

        
    
    """for i in range(4):
        print(new_edge_perm[i], end = " ")
    print()"""
    return rank_permutation_4(new_edge_perm)

cdef int get_EPM_coord(RCube r):
    #basically we assume that edges in middle_slice_edges are fixed in their position and we return the permutation of the remaining 7 edges
    cdef unsigned char[8] new_edge_perm
    j = 0
    for i in range(12):

        if r.edge_perm[i] == middle_slice_edges[0] or r.edge_perm[i] == middle_slice_edges[1] or r.edge_perm[i] == middle_slice_edges[2] or r.edge_perm[i] == middle_slice_edges[3]:
            j += 1
        else:
            offset = r.edge_perm[i]
            if r.edge_perm[i] == 1:
                offset -= 1
            elif 3 <= r.edge_perm[i] <= 7:
                offset -= 2
            elif r.edge_perm[i] == 9:
                offset -= 3
            elif r.edge_perm[i] == 11:
                offset -= 4

            
            new_edge_perm[i-j] = offset

    return rank_permutation_8(new_edge_perm)

cdef long long int get_CPEPM_coord(RCube r):
    cdef long long int cp = get_coord(r, Coord.CP)
    cdef long long int epm = get_EPM_coord(r)

    return epm * MAX_CP + cp
cdef long long int get_THREEFOUR_coord(RCube r):

    cdef long long int max_cp = MAX_CP
    cdef long long int max_msphalf = MAX_MSPHALF
    cdef long long int epm = get_EPM_coord(r)
    cdef long long int cp = get_coord(r, Coord.CP)
    cdef long long int msp = get_MSP_coord(r)

    if get_permutation_parity(cp, 8) == get_permutation_parity(epm, 8):
        msp = msp_reduce_even[msp]
    else:
        msp = msp_reduce_odd[msp]
    

    return epm * max_cp * max_msphalf + cp * max_msphalf + msp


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

cdef unsigned int rank_permutation_12(const unsigned char[12] perm):
    cdef unsigned int rank = 0
    cdef unsigned int fact
    cdef int i, j
    cdef unsigned char used[12]  # Fixed-size array on the stack
    cdef int smaller
    
    # Initialize used array
    for i in range(12):
        used[i] = 0
    
    # Calculate rank
    for i in range(12):
        fact = factorial(12 - i - 1)
        
        # Count smaller elements
        smaller = 0
        for j in range(12):
            if used[j] == 0:
                if j < perm[i]:
                    smaller += 1
                elif j == perm[i]:
                    used[j] = 1
                    break
        
        rank += smaller * fact
    
    return rank

cdef unsigned int rank_permutation_8(const  unsigned char[8] perm):
    cdef unsigned int rank = 0
    cdef unsigned int fact
    cdef int i, j
    cdef unsigned char used[8]
    cdef int smaller
    
    for i in range(8):
        used[i] = 0
    
    for i in range(8):
        fact = factorial(8 - i - 1)
        
        smaller = 0
        for j in range(8):
            if used[j] == 0:
                if j < perm[i]:
                    smaller += 1
                elif j == perm[i]:
                    used[j] = 1
                    break
        
        rank += smaller * fact
    
    return rank

cdef unsigned int rank_permutation_4(const  unsigned char[4] perm):
    cdef unsigned int rank = 0
    cdef unsigned int fact
    cdef int i, j
    cdef unsigned char used[4]
    cdef int smaller
    
    for i in range(4):
        used[i] = 0
    
    for i in range(4):
        fact = factorial(4 - i - 1)
        
        smaller = 0
        for j in range(4):
            if used[j] == 0:
                if j < perm[i]:
                    smaller += 1
                elif j == perm[i]:
                    used[j] = 1
                    break
        
        rank += smaller * fact
    
    return rank

cdef unsigned int rank_permutation_7(const  unsigned char[7] perm):
    cdef unsigned int rank = 0
    cdef unsigned int fact
    cdef int i, j
    cdef unsigned char used[7]
    cdef int smaller
    
    for i in range(7):
        used[i] = 0
    
    for i in range(7):
        fact = factorial(7 - i - 1)
        
        smaller = 0
        for j in range(7):
            if used[j] == 0:
                if j < perm[i]:
                    smaller += 1
                elif j == perm[i]:
                    used[j] = 1
                    break
        
        rank += smaller * fact
    
    return rank

cpdef int get_permutation_parity(unsigned short coord, int n):
    cdef unsigned long long sum_digits = 0
    cdef unsigned short temp_coord = coord
    cdef unsigned short digit = 0
    if (n <= 1):
        return 0

    
    for i in range(n):
        digit = temp_coord % (i + 1)
        sum_digits += digit
        temp_coord /= (i + 1)
        if temp_coord == 0:
            break
    
    return sum_digits % 2
