def func67(a,b):
    x = a
    y = b
    while y:
        x,y = y,x%y
    juan_david = x
    return juan_david

def func68(lst):
    david_cuadros = []
    for x in lst:
        if x not in david_cuadros:
            david_cuadros.append(x)
    return david_cuadros

def func69(s):
    cuadros_molina = ''.join(ch for ch in s if ch.isalpha())
    return cuadros_molina

