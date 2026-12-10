a= list(map(int, input().split()))
tang = True
for i in range(1, len(a)):
  if a[i] <= a[i-1]:
    tang = False
    break
giam = True
for i in range(1, len(a)):
  if a[i] >= a[i-1]:
    giam = False
    break 
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")





