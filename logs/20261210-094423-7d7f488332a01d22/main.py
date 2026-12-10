a = int(int(input()))
anh_xa ={}
for _ in range (a):
  course, score = input().split()
  anh_xa[course] = anh_xa.get(course, 0) + int(score)
for course in anh_xa:
  print(course, anh_xa[course])
