def ikki_matritsa_yigindi(matritsa1, matritsa2):
    if len(matritsa1) != len(matritsa2) or len(matritsa1[0]) != len(matritsa2[0]):
        return "Matritsalar o'lchamlari bir xil emas"
    
    yigindi = [[0 for _ in range(len(matritsa1[0]))] for _ in range(len(matritsa1))]
    
    for i in range(len(matritsa1)):
        for j in range(len(matritsa1[0])):
            yigindi[i][j] = matritsa1[i][j] + matritsa2[i][j]
    
    return yigindi

matritsa1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matritsa2 = [[10, 11, 12], [13, 14, 15], [16, 17, 18]]

print(ikki_matritsa_yigindi(matritsa1, matritsa2))
```

```python
def ikki_matritsa_yigindi(matritsa1, matritsa2):
    if len(matritsa1) != len(matritsa2) or len(matritsa1[0]) != len(matritsa2[0]):
        return "Matritsalar o'lchamlari bir xil emas"
    
    return [[x + y for x, y in zip(row1, row2)] for row1, row2 in zip(matritsa1, matritsa2)]

matritsa1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matritsa2 = [[10, 11, 12], [13, 14, 15], [16, 17, 18]]

print(ikki_matritsa_yigindi(matritsa1, matritsa2))
