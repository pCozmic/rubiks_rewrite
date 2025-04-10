from enum import Enum

import numpy as np
from cube import RCube, F
from cube_constants import middle_slice_edges
from utils import combination_to_index, index_to_combination


class Stage(Enum):
    ONE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    ONETWO = 5

def get_stage_coord(s : Stage, cube : RCube):

    if s == Stage.ONE:
        return int(sum([cube.edge_ori[i] * 2**i for i in range(11)]))
    
    if s == Stage.TWO:
        
        #stage two coord is comprised of two coordinates: co and middle_slice
        co = int(sum([cube.corner_ori[i] * 3**i for i in range(7)]))

        #first we get the indices of the edges of the middle slice and convert it
        middle_slice_indices = np.array(sorted([i for i in range(12) if cube.edge_perm[i] in middle_slice_edges]), dtype=np.int64)
        middle_slice = combination_to_index(middle_slice_indices)

        return co, middle_slice

    if s == Stage.ONETWO:
        eo = get_stage_coord(Stage.ONE, cube)
        co, middle_slice = get_stage_coord(Stage.TWO, cube)
        return eo, co, middle_slice
        
  


    if s == Stage.THREE:
        return 0 #TODO

    if s == Stage.FOUR:
        return 0 #TODO

def cube_from_coord(s : Stage, coord: any):
    if s == Stage.ONE:
        #coord represents the flip of the 11 first edges as a number
        
        edge_ori = [0] * 12
        total_ones = 0
        for i in range(11):
            edge_ori[i] = coord % 2
            total_ones += edge_ori[i]
            coord //= 2

        edge_ori[11] = total_ones % 2
        
        c = RCube()
        c.edge_ori = edge_ori
        #todo this is not the best way to do it

        return c
    if s == Stage.TWO:
        corner_ori = [0] * 8
        co = coord[0]
        total_ori = 0
        for i in range(7):
            corner_ori[i] = co % 3
            total_ori += corner_ori[i]
            co //= 3

        #find the last orientation. the orientations must sum to 0 mod 3
        defect = total_ori % 3
        corner_ori[7] = (3 - defect) % 3

        #now onto the middle slice.
        indices = index_to_combination(coord[1])
        edge_perm = [-1] * 12
        for i in range(4):
            edge_perm[indices[i]] = middle_slice_edges[i]






        c = RCube()
        c.corner_ori = corner_ori
        c.edge_perm = edge_perm
        return c



    if s == Stage.THREE:
        return 0 #TODO
    if s == Stage.FOUR:
        return 0 #TODO
    

    if s == Stage.ONETWO:

        eo = coord[0]
        co = coord[1]
        ms = coord[2]

        edge_ori = np.zeros(12)
        total_ones = 0
        for i in range(11):
            edge_ori[i] = eo % 2
            total_ones += edge_ori[i]
            eo //= 2

        edge_ori[11] = total_ones % 2

        corner_ori = np.zeros(8)
        total_ori = 0
        for i in range(7):
            corner_ori[i] = co % 3
            total_ori += corner_ori[i]
            co //= 3

        #find the last orientation. the orientations must sum to 0 mod 3
        defect = total_ori % 3
        corner_ori[7] = (3 - defect) % 3

        #now onto the middle slice.
        indices = index_to_combination(coord[2])
        edge_perm = np.full(12, -1)
        for i in range(4):
            edge_perm[indices[i]] = middle_slice_edges[i]

        c = RCube()
        c.edge_ori = edge_ori
        c.corner_ori = corner_ori
        c.edge_perm = edge_perm
        return c

            
