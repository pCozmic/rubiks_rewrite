from cube import Move, Face, Mod, RCube
cpdef enum Stage:
    ONE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    ONETWO = 5
    EF = 6
    CT = 7
    MS = 8



cdef int MAX_MS = 495
cdef int MAX_EF = 2048
cdef int MAX_CT = 2187

cdef struct State:

    unsigned int ef
    unsigned int ct
    unsigned int ms

cdef apply_move(Face face, Mod mod, State *s):
    s.ef = ef_effect[s.ef][<int> face][<int> mod]
    s.ct = ct_effect[s.ct][<int> face][<int> mod]
    s.ms = ms_effect[s.ms][<int> face][<int> mod]

cdef onetwo_coord(State *s):
    cdef long long res = s.ef * MAX_CT * MAX_MS + s.ct * MAX_MS + s.ms



def init_state(State *s):
        s.ef = 0
        s.ct = 0
        s.ms = 81 #since the middle slice edges dont sit in 0 1 2 3 slots, it has non-zero index by default

cdef apply_move(Move m):
    pass





#here instead of making the moves nicely, we will just make a giant lookup table for each move
#then, new_coord = ms_effect[old_coord][face][mod]
#and the same goes fot the rest of the coords
cdef unsigned int ms_effect[495][6][3]
cdef unsigned int ef_effect[495][6][3]
cdef unsigned int eo_effect[495][6][3]  


cdef init_move_lookups():

    #init ms_effect
    init_ms_effect()

    #init ef_effect
    init_ef_effect()

    #init eo_effect
    init_eo_effect()



cdef init_ms_effect():

    #init to 0 so we can make sure we initialized all the values later
    for i in range(495):
        for j in range(6):
            for k in range(3):
                ms_effect[i][j][k] = 0

    #
    for i in range(495):
        r = RCube()

cdef init_ef_effect():
    cdef unsigned char total_ones = 0

    r = RCube()
    for ef in range(2048):
        #we need to "unrank" the ef coordinate to find the edge_flip
        total_ones = 0
        for i in range(11):
            #get the i-th bit in ef
            if ef & (1 << i):
                r.edge_flip[i] = 1
                total_ones += 1
            else:
                r.edge_flip[i] = 0
        if total_ones % 2 == 0:
            r.edge_flip[11] = 0
        else:
            r.edge_flip[11] = 1

        for face in range(6):
            for mod in range(3):
                ef_effect[ef][face][mod] = r.get_coord(Stage.EF)





cdef init_eo_effect():
    cdef unsigned char total_ones = 0

    r = RCube()
    for ef in range(2048):
        #we need to "unrank" the ef coordinate to find the edge_flip
        total_ones = 0
        for i in range(11):
            #get the i-th bit in ef
            if ef & (1 << i):
                r.edge_flip[i] = 1
                total_ones += 1
            else:
                r
        

        
        
        


        
cpdef get_coord(self, Stage s):
        cdef int res = 0
        if s == Stage.EF:
            for i in range(11):
                res += self.edge_flip[i] * (2 ** i)
            return res
        
        if s == Stage.CT:
            for i in range(7):
                res += self.corner_twist[i] * (3 ** i)
            return res

        if s == Stage.MS:

            #first we find the indices of the middle slice elements
            return get_MS_coord(self)

        if s == Stage.ONETWO:
            return get_ONETWO_coord(self)
        
        if s == Stage.ONE:
            return self.get_coord(Stage.EF)
        if s == Stage.TWO:
            return get_TWO_coord(self)


cdef get_MS_coord(RCube r):
    cdef unsigned char indices[4]
    cdef int res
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

cdef get_ONETWO_coord(RCube r):
    cdef int ef = r.get_coord(Stage.EF)
    cdef int ct = r.get_coord(Stage.CT)
    cdef int ms = r.get_coord(Stage.MS)

    cdef long long res = ef * MAX_CT * MAX_MS + ct * MAX_MS + ms

    return res

cdef get_TWO_coord(RCube r):
    cdef int ct = r.get_coord(Stage.CT)
    cdef int ms = r.get_coord(Stage.MS)
    
    cdef long res = ms * MAX_CT + ct

    return res

cpdef int combination_to_index(unsigned char combo[4]):
   
    cdef unsigned char c0, c1, c2, c3 # Use appropriate C integer type
    c0 = combo[0]
    c1 = combo[1]
    c2 = combo[2]
    c3 = combo[3]

    cdef int index = 0 # Use C int for the result

    index += combinations(c3, 4)
    index += combinations(c2, 3)
    index += combinations(c1, 2)
    index += combinations(c0, 1)

    return index














