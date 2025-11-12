def row_with_max_ones(R, C, elements):
    # Convert flat list into a 2D matrix
    matrix = [elements[i*C:(i+1)*C] for i in range(R)]

    max_count = -1
    max_row_index = -1

    for i in range(R):
        count_ones = matrix[i].count(1)
        if count_ones > max_count:
            max_count = count_ones
            max_row_index = i

    return max_row_index

# Example usage
R = 3
C = 3
elements = [0, 1, 0, 1, 1, 0, 1, 1, 1]  # flat input
result = row_with_max_ones(R, C, elements)
print("Output:", result)
