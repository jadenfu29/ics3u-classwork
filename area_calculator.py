def square(a):
    return(a**2)
def rectangle(a,b):
    return(a*b)
def circle(a):
    return(3.14*a**2)
def triangle(a,b):
    return(a*b/2)

while True:
    x = input("What shape: ")
    if x =="square":
        print(square(int(input("Side: "))))
    if x == "rectangle":
        print(rectangle(int(input("Length: ")),int(input("Width: "))))
    if x == "circle":
        print(circle(int(input("Radius: "))))
    if x == "triangle":
        print(triangle(int(input("Base: ")),int(input("Height: "))))