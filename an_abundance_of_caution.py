# a function to convert a decimal to a percentage
def convert(a):
    if a<0 or a>1:
        raise ValueError
    if type(a)!=float:
        raise TypeError
    #a should be a float between 0-1
    return round(a*100,2)

def main():
    convert(0.4)

