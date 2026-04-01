import turtle as t 
import random as rand

Kenneth = t.Turtle()
Kenneth.width(10)
Kenneth.color("blue")
Kenneth.shape("turtle")
Kenneth.speed(0)
färg = ["blue", "purple" , "red" , "green" , "orange" ]

for i in range (144):
    Kenneth.forward(10)
    Kenneth.color(rand.choice(färg))
    Kenneth.right(2.5)


t.done()
