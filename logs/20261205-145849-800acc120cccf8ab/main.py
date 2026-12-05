def is_perfect_number(x):
  tong = 0
  for i in range(1, x):
    if x % i == 0:
      tong +=i
  return tong == x
x = int(input())
print(is_perfect_number(x))