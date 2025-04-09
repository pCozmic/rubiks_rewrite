#the purpose of this file is to load the tables into memory and make them accessible
#them accessible to be used by the solver

from solver import Stage

tables = {
    Stage.ONE : [],
    Stage.TWO : [],
    Stage.THREE : [],
    Stage.FOUR : []
}






if __name__ != '__main__':
    with open("stage_one", "rb") as f:

        #byte array
        tables[Stage.ONE] = f.read()

    #TODO

    
