count = 0
for i in range(1, 501):
    cube_root = round(i ** (1/3))
    if cube_root ** 3 == i:
        count += 1
print(count)
