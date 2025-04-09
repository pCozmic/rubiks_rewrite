from enum import Enum
from cube import RCube
from stage_util import Stage

def get_stage_coord(s : Stage, cube : RCube):

    if s == Stage.ONE:
        return sum([2**cube.edge_ori[i] for i in range(11)])
    
    if s == Stage.TWO:
        return 0 #TODO


    if s == Stage.THREE:
        return 0 #TODO

    if s == Stage.FOUR:
        return 0 #TODO


def get_sol(s : Stage, cube : RCube):

    #basic idea is that for each stage, iteratively apply all the moves,
    #and check which moves reduce the distance to the solved cube, store that
    #return a list of moves.
    pass
    
