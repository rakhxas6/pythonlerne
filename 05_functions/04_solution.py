import math

def circle_stats(r):
   area =  math.pi * r ** 2
   circumference = 2 * math.pi * r
   return area, circumference

a, c = circle_stats(3)
print("Area: ", f"{a:.2f}", "Circumference: ", f"{c:.2f}")