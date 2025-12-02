print('physics formula calculator')
print('choose a formula')
print('a -> v = d / t')
print('b -> v = u + at')
print('c -> f = ma')
print('d -> v = u + gt')
print('e -> r = u * T')

choice = input("Enter a, b, c, d, e,").lower()

if choice == "a":
    print('\nFormula selected: v = d / t')
    d = float(input('enter distance (d):'))
    t = float(input('enter time (t):'))
    v = d / t
    print('velocity =', v, "m/s")


elif choice == "b":
    print('\nFormula selected: v = u + at')
    u = float(input('enter initial velocity (u):'))
    a = float(input('enter acceleration (a):'))
    t = float(input('enter time (t)'))
    v = u + (a * t)
    print('velocity =', v, "m/s")


elif choice == "c":
    print('\nFormula selected: f = ma')
    m = float(input('enter mass (m):'))
    a = float(input('enter acceleration (a):'))
    f = (m * a)
    print('force =', f, "n")


elif choice == "d":
    print('\nFormula selected: v = u + gt')
    u = float(input('enter initial velocity (u):'))
    g = float(input('enter gravity (g):'))
    t = float(input('enter time (t):'))
    v = u + (g * t)
    print('velocity =', v, "m/s")


elif choice == "e":
    print('\nFormula selected: r = u * T')
    u = float(input('enter initial velocity (u):'))
    T = float(input('enter time of flight (T):'))
    r = u * T
    print('range =', r, "m")

else:
    print('no formular selected')