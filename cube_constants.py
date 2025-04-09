
from enum import Enum
class Face(Enum):
    FRONT = 0
    RIGHT = 1
    BACK = 2
    LEFT = 3
    UP = 4
    DOWN = 5
class Mod(Enum):
    NORMAL = 0
    DOUBLE = 1
    INVERSE = 2

edge_cycles = {
    Face.FRONT : [0,4,8,10],
    Face.RIGHT : [5,9,6,1],
    Face.BACK : [2,6,10,7],
    Face.LEFT : [3,7,11,4],
    Face.UP : [3,2,1,0],
    Face.DOWN : [11,10,9,8]
}
corner_cycles = {
    Face.FRONT : [0,4,5,1],
    Face.RIGHT : [1,5,6,2],
    Face.BACK : [2,6,7,3],
    Face.LEFT : [3,7,4,0],
    Face.UP : [3,0,1,2],
    Face.DOWN : [7,6,5,4]
}
flip_edges = {
    Face.FRONT : False,
    Face.RIGHT : False,
    Face.BACK : False,
    Face.LEFT : False,
    Face.UP : True,
    Face.DOWN : True
}
corner_twist_increments = {
    Face.FRONT : [2,1,2,1],
    Face.RIGHT : [],
    Face.BACK : [1,2,1,2],
    Face.LEFT : [],
    Face.UP : [1,2,1,2],
    Face.DOWN : [2,1,2,1]
}
middle_slice_edges = [0,2,8,5]


