def bubble_sort(arr):
  n = len(arr)

  for i in range(n):
    swapped = False

    for j in range(0, n-i-1):

      if arr[j] > arr[j+1]:
        arr[j], arr[j+1] = arr[j+1], arr[j]
        swapped = True

    if (swapped == True):
      break

if __name__ == "__main__":
  arr = [5, 6, 1, 3]

  bubble_sort(arr)
  for i in range(len(arr)):
    print("%d" % arr[i], end=" ")