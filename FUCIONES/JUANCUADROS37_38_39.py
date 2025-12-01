def func37(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    cuadros = x
    return cuadros

def func38(lst):
    molina = []
    for x in lst:
        if x not in molina:
            molina.append(x)
    return molina

def func39(s):
    juan_david = ''.join(ch for ch in s if ch.isalpha())
    return juan_david

