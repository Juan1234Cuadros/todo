def func13(s):
    cuadros_molina = s[::-1]
    return cuadros_molina

def func14(n):
    juan = 1
    i = 1
    while i<=n:
        juan *= i
        i += 1
    return juan

def func15(s):
    david = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            david += 1
    return david

