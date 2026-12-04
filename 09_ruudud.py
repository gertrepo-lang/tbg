from turtle import *

mitu = int(input("Mitu ruutu joonistada? "))
speed(0)

for r in range(mitu):
    for i in range(4):
        forward(100)
        right(90)
    right(360 / mitu)

done()
