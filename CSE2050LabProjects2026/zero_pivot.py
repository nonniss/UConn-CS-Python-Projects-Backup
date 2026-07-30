# Name: Alondra Martinez 
#Lab partner: Isabella Thomas
#Lab 7

def find_zero(numbers):
    # set the starting and ending indices
    left = 0
    right = len(numbers) - 1

    # keep searching while the range is valid
    while left <= right:
        # find the middle index
        mid = (left + right) // 2

        # check if the middle element is zero
        if numbers[mid] == 0:
            return mid
        # if the middle is negative, zero must be to the right
        elif numbers[mid] < 0:
            left = mid + 1
        # if the middle is positive, zero must be to the left
        else:
            right = mid - 1

    # return -1 if zero is not found (should not happen)
    return -1


def bubble_sort_negative(numbers, zero_index):
    # only sort elements before zero
    n = zero_index

    # repeat passes
    for i in range(n):
        swapped = False  # track if any swaps happen this pass

        # compare adjacent elements
        for j in range(0, n - i - 1):
            if numbers[j] > numbers[j + 1]:
                # swap if out of order
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        # if no swaps happened, list is sorted, exit early
        if not swapped:
            break


def quick_sort_positive(numbers, zero_index):

    # helper function to partition sublist
    def partition(arr, low, high):
        pivot = arr[high]  # choose last element as pivot
        i = low - 1        # index of smaller element

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]  # swap if smaller
        arr[i + 1], arr[high] = arr[high], arr[i + 1]  # place pivot
        return i + 1

    # recursive quicksort function
    def quick_sort(arr, low, high):
        if low < high:
            pi = partition(arr, low, high)
            quick_sort(arr, low, pi - 1)
            quick_sort(arr, pi + 1, high)

    start = zero_index + 1
    end = len(numbers) - 1
    if start < end:
        quick_sort(numbers, start, end)


def sort_zero_pivoted(numbers):
    # find the index of zero first
    zero_index = find_zero(numbers)

    # sort the negative numbers before zero
    bubble_sort_negative(numbers, zero_index)

    # sort the positive numbers after zero
    quick_sort_positive(numbers, zero_index)

    # return the sorted list
    return numbers


if __name__ == "__main__":
    # example usage
    test_list = [-5, -8, -2, 0, 4, 1, 7, 3]
    print("Original list:", test_list)

    sorted_list = sort_zero_pivoted(test_list)
    print("Sorted list:", sorted_list)