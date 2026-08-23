import turtle as t

t.pendown()
t.penup()
t.goto(-250,250)

#creating a sqaure
t.forward(100)
t.pendown()
t.forward(100)
t.right(90)
t.forward(100)
t.right(90)
t.forward(100)
t.right(90)
t.right(90)
t.left(90)
t.forward(100)


#creating square with loop
for i in range(1,5):
    t.forward(200)
    t.right(90)

#
#to change the position of cursor and change color
t.penup()
t.goto(0,0)
t.pendown()
t.color('red')

#to create circle
t.circle(20)
t.circle(200)
t.circle(100)

#to create a multiple circle with color blue and using loop
t.color('blue')
t.speed(200)
for i in range ( 1,181):
    t.circle(i)


t.goto(20,-30)
t.color('red')
t.speed(100)
for i in range(1,90):
    t.circle(i)






t.exitonclick()