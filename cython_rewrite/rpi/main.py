#this is the main file that controls all the behaviour of the robot


#init cameras


#init solver


while 1:


    #detect a button press
    if button press:
        exec()



def exec():

    #creates a cube instance.


    #gathers data from both cameras

    col = analyze_cube()

    RCube c = from_colors(col)

    ms = solver.solution(c)

    motors.run(ms)




