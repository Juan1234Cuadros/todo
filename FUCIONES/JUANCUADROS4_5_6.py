def func4(n):
    juan_david = 1
    i = 1
    while i<=n:
        juan_david *= i
        i += 1
    return juan_david

def func5(s):
    david_cuadros = 0
    for ch in s:
        if ch.lower() in 'aeiou':
            david_cuadros += 1
    return david_cuadros

def func6(n):
    a,b = 0,1
    i = 0
    while i<n:
        a,b = b,a+b
        i += 1
    cuadros_molina = a
    return cuadros_molina

