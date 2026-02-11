
#Donovan & Yunfei

import turtle
Kyle = turtle.Turtle()

Kyle.up()
Kyle.goto(-200,50)
Kyle.down()
Kyle.color("blue")

Kyle.begin_fill()
for i in range(2):
    Kyle.forward(400)
    Kyle.left(90)
    Kyle.forward(100)
    Kyle.left(90)

    
Kyle.end_fill()

Kyle.up()
Kyle.goto(-200,-50)
Kyle.down()
 
Kyle.begin_fill()
for i in range(2):
     Kyle.forward(400)
     Kyle.right(90)
     Kyle.forward(100)
     Kyle.right(90) 
     
Kyle.end_fill()
 
Kyle.up()
Kyle.goto(-40,-75)
Kyle.down()

Kyle.color("red")
Kyle.begin_fill()
Kyle.circle(75)
Kyle.end_fill()

Kyle.up()
Kyle.goto(-40,-50)
Kyle.down()

Kyle.color("yellow")
Kyle.begin_fill()
Kyle.circle(50)
Kyle.end_fill()
 
Kyle.up()
Kyle.goto(10,0)
Kyle.down()

Kyle.color("white")
Kyle.begin_fill()
Kyle.left(90)
Kyle.forward(20)
Kyle.right(60)
Kyle.forward(35)
Kyle.right(120)
Kyle.forward(80)
Kyle.right(120)
Kyle.forward(45)
Kyle.end_fill()

