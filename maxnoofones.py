T = int(input())  # number of test cases

for _ in range(T):
    n, m = map(int, input().split())
    matrix = [list(map(int, input().split())) for _ in range(n)]

    max_ones = 0
    row_index = -1

    for i in range(n):
        count_ones = sum(matrix[i])  # sum of row = number of 1s
        if count_ones > max_ones:
            max_ones = count_ones
            row_index = i

    if max_ones == 0:
        print(-1)
    else:
        print(row_index)
