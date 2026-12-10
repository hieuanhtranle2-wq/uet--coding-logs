name = input()
sinh_nhat = input()
current_year = int(input())
nam_sinh = int(sinh_nhat.split("-")[2])
so_tuoi = current_year - nam_sinh
if so_tuoi < 0:
    print(f"Calculated age is negative ({so_tuoi})!")
else:
    print({"name": name, "age": so_tuoi})