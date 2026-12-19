import math
import os
import time

def draw(arr, active=(), title="All Sorting Algorithm", clear=True, delay=0.25):
    if clear:
        os.system('cls' if os.name == "nt" else 'clear')
    print(f"{title}")
    if not arr:
        return

    max_height = 12
    min_val, max_val = min(arr), max(arr)
    if all(isinstance(val, int) for val in arr) and min_val >= 0 and max_val <= max_height:
        heights = arr
    elif max_val == min_val:
        heights = [1] * len(arr)
    else:
        heights = [
            1 + round((val - min_val) * (max_height - 1) / (max_val - min_val))
            for val in arr
        ]

    top = max(heights)
    width = max(2, max(len(str(val)) for val in arr))

    print("  " + " ".join(("◆" if i in active else " ").rjust(width) for i in range(len(arr))))
    
    for row in range(top, 0, -1):
        line = "  " + " ".join(
            (("█" if i in active else "*") if h >= row else " ").rjust(width)
            for i, h in enumerate(heights)
        )
        print(line)
        
    print("  " + " ".join(f"{val:>{width}}" for val in arr))
    if delay > 0:
        time.sleep(delay)

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            draw(arr, (j, j + 1), "Bubble Sort")
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                draw(arr, (j, j + 1), "Bubble Sort")
    draw(arr, (), "BUBBLE SORT - DONE!", delay=0)

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            draw(arr, (min_idx, j), "Selection Sort")
            if arr[j] < arr[min_idx]:
                min_idx = j
                draw(arr, (i, min_idx), "Selection Sort")
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        draw(arr, (i, min_idx), "Selection Sort")
    draw(arr, (), "SELECTION SORT - DONE!", delay=0)

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        draw(arr, (i,), "Insertion Sort")
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            draw(arr, (j, j + 1), "Insertion Sort")
            j -= 1
        arr[j + 1] = key
        draw(arr, (j + 1,), "Insertion Sort")
    draw(arr, (), "INSERTION SORT - DONE!", delay=0)


def merge_sort(arr, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    if left >= right:
        if left == 0 and right == len(arr) - 1:
            draw(arr, (), "MERGE SORT - DONE!", delay=0)
        return

    mid = (left + right) // 2
    merge_sort(arr, left, mid)
    merge_sort(arr, mid + 1, right)
    merge(arr, left, mid, right)
    
    if left == 0 and right == len(arr) - 1:
        draw(arr, (), "MERGE SORT - DONE!", delay=0)

def merge(arr, left, mid, right):
    L = arr[left:mid + 1]
    R = arr[mid + 1:right + 1]
    i = j = 0
    k = left

    while i < len(L) and j < len(R):
        draw(arr, (k,), "Merge Sort")
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        draw(arr, (k,), "Merge Sort")
        k += 1

    while i < len(L):
        arr[k] = L[i]
        draw(arr, (k,), "Merge Sort")
        i += 1
        k += 1

    while j < len(R):
        arr[k] = R[j]
        draw(arr, (k,), "Merge Sort")
        j += 1
        k += 1



def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)
    if low == 0 and high == len(arr) - 1:
        draw(arr, (), "QUICK SORT - DONE!", delay=0)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        draw(arr, (j, high), "Quick Sort")
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            draw(arr, (i, j, high), "Quick Sort")
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    draw(arr, (i + 1, high), "Quick Sort")
    return i + 1



def parse_number(text):
    try:
        return int(text)
    except ValueError:
        val = float(text)
        if not math.isfinite(val):
            raise ValueError("Number must be finite.")
        return int(val) if val.is_integer() else val

def get_array_input():
    data = []
    print("Enter numbers one by one (positive, zero, negative, or decimal).")
    print("Press Enter on a blank line or type 'done' to finish.\n")
    while True:
        raw = input(f"  Number {len(data) + 1}: ").strip()
        if raw == "" or raw.lower() == "done":
            if data:
                break
            print("  Please enter at least one number first.")
            continue
        try:
            data.append(parse_number(raw))
        except ValueError:
            print("  Invalid input. Enter any valid number (e.g. -5, 0, 3.5, 12) or 'done'.")
    return data

if __name__ == "__main__":
    data = get_array_input()

    algorithms = [
        ("BUBBLE SORT - DONE!", bubble_sort),
        ("SELECTION SORT - DONE!", selection_sort),
        ("INSERTION SORT - DONE!", insertion_sort),
        ("MERGE SORT - DONE!", merge_sort),
        ("QUICK SORT - DONE!", quick_sort),
    ]
    pause_after_sort = 2
    results = []

    for title, sort_fn in algorithms:
        arr = data.copy()
        start = time.perf_counter()
        sort_fn(arr)
        elapsed = time.perf_counter() - start
        results.append((title, arr, elapsed))
        print(f"Elapsed time: {elapsed:.2f}s")
        time.sleep(pause_after_sort)

    col_width = max(2, max(len(str(val)) for val in data))
    divider = "-" * max(26, 2 + len(data) * (col_width + 1) - 1)
    os.system('cls' if os.name == "nt" else 'clear')
    print(f"Original Data: {data}\n")
    for title, arr, elapsed in results:
        draw(arr, (), title, clear=False, delay=0)
        print(f"Elapsed time: {elapsed:.2f}s")
        print(divider)