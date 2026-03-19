def f(x):
    return (x**3) - x - 2

a = 1
b = 2
tolerance = 0.00001

while (b-a) >= tolerance:
    c = (a+b) /2

    if (f(c) * f(a) > 0) :
        a = c
    else:
        b = c

print(f"-- Approximate root: {c} --")