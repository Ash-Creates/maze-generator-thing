import turtle
import random

t = turtle.Turtle()
s = turtle.Screen()
p = turtle.Turtle()
c = s.getcanvas()

# Turtle Setup #
s.title("Maze Game")
p.hideturtle()
t.hideturtle()
msize = int(s.numinput("Enter Grid Size", "Grid Size :"))
t.showturtle()
tsize = 21
t.speed(0)
t.shape("square")
t.color("black", "white")
t.penup()
p.penup()
p.speed(0)
vpos = []
rt = 0
i = -2
print("Generating Maze . . .")

# Draws walls #
t.goto(tsize * -msize / 2, tsize * msize / 2)
for i in range(msize):
    global wsize
    wsize = 5
    t.shapesize(1, 1, wsize)
    for i in range(msize):
        t.stamp()
        t.goto(t.xcor() + tsize, t.ycor())
    t.goto(tsize * -msize / 2, t.ycor() - tsize)
t.color(s.bgcolor())
t.shapesize((tsize - wsize) / tsize, (tsize - wsize) / tsize, 0)
t.goto(t.xcor(), t.ycor() + tsize)
vpos.append(t.pos())
print("Carving Paths . . .")

# Main Loop #
while True:
    
    # Chooses a random direction to go to #
    dir = random.randint(1, 4)
    
    # Reccursive Backtracing Logic #
    if rt > 10:
        t.stamp()
        if ((vpos[i][0] + tsize, vpos[i][1]) not in vpos and vpos[i][0] + tsize < tsize * (msize / 2)):
            t.goto(vpos[i])
            for i in range(2):
                t.stamp()
                t.goto(t.xcor() + tsize / 2, t.ycor())
            vpos.append(t.pos())
            
        elif ((vpos[i][0], vpos[i][1] + tsize) not in vpos and vpos[i][1] + tsize < tsize * ((msize + 1) / 2)):
            t.goto(vpos[i])
            for i in range(2):
                t.stamp()
                t.goto(t.xcor(), t.ycor() + tsize / 2)
            vpos.append(t.pos())
            
        elif ((vpos[i][0] - tsize, vpos[i][1]) not in vpos and vpos[i][0] - tsize > tsize * ((-msize - 1) / 2)):
            t.goto(vpos[i])
            for i in range(2):
                t.stamp()
                t.goto(t.xcor() - tsize / 2, t.ycor())
            vpos.append(t.pos())
            
        elif ((vpos[i][0], vpos[i][1] - tsize) not in vpos and vpos[i][1] - tsize > tsize * (-msize / 2)):
            t.goto(vpos[i])
            for i in range(2):
                t.stamp()
                t.goto(t.xcor(), t.ycor() - tsize / 2)
            vpos.append(t.pos())
        
        # Maze Completion Detction #
        else:
            i -= 1
            if i <= -len(vpos):
                print("Maze Complete")
                break
    
    # Erase and go forward in the direction choosen if the cell forward has not been visited #
    
    # Go Right #
    if (dir == 1):
        if (t.xcor() + tsize < tsize * (msize / 2)):
            if all(pos != (t.xcor() + tsize, t.ycor()) for pos in vpos):
                for i in range(2):
                    t.stamp()
                    t.goto(t.xcor() + tsize / 2, t.ycor())
                vpos.append(t.pos())
                rt -= 1
            else:
                rt += 1
        else:
            rt += 1
    
    # Go Up #
    elif dir == 2:
        if (t.ycor() + tsize < tsize * ((msize + 1) / 2)):
            if all(pos != (t.xcor(), t.ycor() + tsize) for pos in vpos):
                for i in range(2):
                    t.stamp()
                    t.goto(t.xcor(), t.ycor() + tsize / 2)
                vpos.append(t.pos())
                rt -= 1
            else:
                rt += 1
        else:
            rt += 1
    
    # Go Left #
    elif dir == 3:
        if (t.xcor() - tsize > tsize * ((-msize - 1) / 2)):
            if all(pos != (t.xcor() - tsize, t.ycor()) for pos in vpos):
                for i in range(2):
                    t.stamp()
                    t.goto(t.xcor() - tsize / 2, t.ycor())
                vpos.append(t.pos())
                rt -= 1
            else:
                rt += 1
        else:
            rt += 1
    
    # Go Down #
    elif dir == 4:
        if (t.ycor() - tsize > tsize * (-msize / 2)):
            if all(pos != (t.xcor(), t.ycor() - tsize) for pos in vpos):
                for i in range(2):
                    t.stamp()
                    t.goto(t.xcor(), t.ycor() - tsize / 2)
                vpos.append(t.pos())
                rt -= 1
            else:
                rt += 1
        else:
            rt += 1