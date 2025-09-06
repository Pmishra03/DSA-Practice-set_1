lists = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Diagonal1", )
print([lists[i][len(lists)-i-1] for i in range(len(lists))])
