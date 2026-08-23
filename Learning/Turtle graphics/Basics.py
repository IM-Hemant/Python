import turtle as t


#to draw the line
t.goto(-100,-100)
t.goto(100,-10)
t.goto(200,10)

#to go to a position without drawing a line
t.penup()
t.goto(50,-50)

#to again draw the line from the position 
t.pendown()
t.goto(150,-50)

#to change the color
t.color('blue')
t.goto(250,80)

#to change the pen size
t.pensize(20)
t.goto(50,80)
t.pensize(2)
t.goto(50,30)

#to change speed
t.speed(50)
t.goto(-350,40)
t.goto(-350,140)

#to change background color
t.getscreen().bgcolor('yellow')

#to move forward from the current position
t.forward(300)

#to rotate cursor from current position
t.left(90)
t.forward(30)
t.right(180)
t.speed(1)
t.forward(300)





t.exitonclick()