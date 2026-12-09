a = eval(input())
b = eval(input())
c =a.copy()
for d, e in b.items():
  c[d] = c.get(d, 0) + e
f = sorted(c.items())
print(dict(f))







