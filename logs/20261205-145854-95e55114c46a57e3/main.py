def sum_of_digits(n):
  tong = 0
  while n > 0:
    tong += n % 10
    n = n // 10
  return tong
n = int(input())
print(sum_of_digits(n))