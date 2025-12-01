def func97(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    cuadros_molina = x
    return cuadros_molina

def func98(lst):
    juan = []
    for x in lst:
        if x not in juan:
            juan.append(x)
    return juan

def func99(s):
    david = ''.join(ch for ch in s if ch.isalpha())
    return david

