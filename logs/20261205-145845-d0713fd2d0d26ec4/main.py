def hamming_distance(x, y):
  count = 0
  if x < y:
    x, y = y, x
  while x != 0:
    bit_x = x % 2
    bit_y = y % 2
    x= x // 2
    y= y // 2
    if bit_x != bit_y:
      count +=1
  return count
x, y = map(int, input().split())
print(hamming_distance(x, y))