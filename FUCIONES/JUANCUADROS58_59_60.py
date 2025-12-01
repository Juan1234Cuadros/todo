def func58(lst):
    cuadros = []
    for x in lst:
        if x not in cuadros:
            cuadros.append(x)
    return cuadros

def func59(s):
    molina = ''.join(ch for ch in s if ch.isalpha())
    return molina

def func60(lst):
    juan_david = sorted(lst)
    return juan_david

