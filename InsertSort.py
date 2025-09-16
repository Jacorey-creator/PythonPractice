def insertion_sort(arr):
    for index in range(1, len(arr)):
        innerloop = index
        while arr[innerloop - 1] > arr[innerloop] and innerloop > 0:
            arr[innerloop - 1], arr[innerloop] = arr[innerloop], arr[innerloop - 1]
            innerloop -= 1

arr = [2, 6, 5, 1, 3, 4]

insertion_sort(arr)
print(arr)