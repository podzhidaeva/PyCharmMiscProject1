def Two_Sum(arr, target):
    new_arr = []
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] + arr[j] == target:
                new_arr.append([arr[i], arr[j]])
    return new_arr
arr1 = [2, 7, 11, 15]
print(Two_Sum(arr1, 9))