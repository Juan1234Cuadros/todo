def func7(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    juan = x
    return juan

def func8(lst):
    david = []
    for x in lst:
        if x not in david:
            david.append(x)
    return david

def func9(s):
    cuadros = ''.join(ch for ch in s if ch.isalpha())
    return cuadros

