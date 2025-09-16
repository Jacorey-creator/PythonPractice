def selection_sort(arr):
    for index in range(0, len(arr) - 1):
        selection = index
        for innerloop in range(index + 1, len(arr)):
            if arr[innerloop] < arr[selection]:
                selection = innerloop
        arr[index], arr[selection] = arr[selection], arr[index] # swap


arr = [2, 6, 5, 1, 3, 4]
selection_sort(arr)
print(arr)