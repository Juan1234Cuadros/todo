def func28(lst):
    juan = []
    for x in lst:
        if x not in juan:
            juan.append(x)
    return juan

def func29(s):
    david = ''.join(ch for ch in s if ch.isalpha())
    return david

def func30(lst):
    cuadros = sorted(lst)
    return cuadros

