import turtle
turtle.Screen().bgcolor("white")
turtle.Screen().setup(400,600)

pencil = turtle.Turtle()
side = int(input("Ener the numbers of sides for polygon"))
angle = 360/side
for i in range(side):
    pencil.forward(10)
    pencil.left(angle)

turtle.done()