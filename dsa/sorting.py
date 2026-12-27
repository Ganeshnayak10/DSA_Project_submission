def bubble_sort(records, key="name"):
    arr, comparisons = list(records), 0
    for end in range(len(arr)-1, 0, -1):
        swapped = False
        for i in range(end):
            comparisons += 1
            if str(arr[i].get(key, "")).lower() > str(arr[i+1].get(key, "")).lower():
                arr[i], arr[i+1] = arr[i+1], arr[i]
                swapped = True
        if not swapped: break
    return arr, comparisons

def insertion_sort(records, key="name"):
    arr, comparisons = list(records), 0
    for i in range(1, len(arr)):
        current, j = arr[i], i-1
        while j >= 0:
            comparisons += 1
            if str(arr[j].get(key, "")).lower() <= str(current.get(key, "")).lower():
                break
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = current
    return arr, comparisons
