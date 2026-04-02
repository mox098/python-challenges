a=int(input("enter a value"))
b=int(input("enter a value"))
c=int(input("enter a value"))

print(f"Before: a={a}, b={b},c={c}")
a, b, c = c, a, b 
print(f"After:  a={a}, b={b}, c={c}")