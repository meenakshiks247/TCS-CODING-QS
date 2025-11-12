def is_subset(arr1, arr2):
    freq = {}
    for num in arr1:
        if num not in freq:
             freq[num] = 1 
        else:
            freq[num] += 1


    for num in arr2:
        if num not in freq or freq[num] == 0:
            return False
        freq[num] -= 1

    return True
