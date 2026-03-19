def f(x):
    return x**2 - 4 


x0 = float(input("Enter x0: ").strip())
x1 = float(input("Enter x1: ").strip())

tolerance = 0.00001

while abs(f(x1)) >= tolerance:
    x2 = x1 - f(x1) * ((x1 - x0) / (f(x1) - f(x0)))

    x0 = x1
    x1 = x2

print("-"*40)
print(f"Approximate root: {x1}")