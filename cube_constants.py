
from enum import Enum

import numpy as np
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
    Face.FRONT : np.array([0,4,8,5], dtype=np.int32),
    Face.RIGHT : np.array([5,9,6,1], dtype=np.int32),
    Face.BACK : np.array([2,6,10,7], dtype=np.int32),
    Face.LEFT : np.array([3,7,11,4], dtype=np.int32),
    Face.UP : np.array([3,2,1,0], dtype=np.int32),
    Face.DOWN : np.array([11,10,9,8], dtype=np.int32)
}
corner_cycles = {
    Face.FRONT : np.array([0,4,5,1], dtype=np.int32),
    Face.RIGHT : np.array([1,5,6,2], dtype=np.int32),
    Face.BACK : np.array([2,6,7,3], dtype=np.int32),
    Face.LEFT : np.array([3,7,4,0], dtype=np.int32),
    Face.UP : np.array([3,0,1,2], dtype=np.int32),
    Face.DOWN : np.array([7,6,5,4], dtype=np.int32)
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
    Face.FRONT : np.array([1,2,1,2], dtype=np.int32),
    Face.RIGHT : np.array([], dtype=np.int32),
    Face.BACK : np.array([1,2,1,2], dtype=np.int32),
    Face.LEFT : np.array([], dtype=np.int32),
    Face.UP : np.array([1,2,1,2], dtype=np.int32),
    Face.DOWN : np.array([2,1,2,1], dtype=np.int32)
}
middle_slice_edges = np.array([0,2,8,5], dtype=np.int32)


