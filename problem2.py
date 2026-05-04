def min_operations(arr, k):
    base = arr[0] % k

    for i in range(len(arr)):
        if arr[i] % k != base:
            return -1

    arr = sorted(arr)
    target = arr[len(arr)//2]

    count = 0
    for i in range(len(arr)):
        diff = abs(arr[i] - target)
        count += diff // k

    return count


print(min_operations([2, 4, 6, 8, 10], 2))
