n = 7

# Створюємо порожній список для матриці
matrix = []

for i in range(n):
    row = []
    for j in range(n):
        if j in [1, 3, 5]:
            row.append(0)
        else:
            row.append(1)
    matrix.append(row)

# матриця
for row in matrix:
    for elem in row:
        print(elem, end=" ")
    print()
