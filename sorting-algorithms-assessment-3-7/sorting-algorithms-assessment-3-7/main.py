"""
Assessment 3.7: Sorting Algorithms
Sorting method: Insertion Sort
Name: Rina Rich D. Estrada
"""

FULL_NAME = "Rina Rich D. Estrada"


def build_unsorted_array(full_name):
    """Keep letters only (symbols and spaces excluded) and discard
    duplicate letters (case-insensitive), keeping the first occurrence."""
    letters = []
    seen = set()
    for ch in full_name:
        if not ch.isalpha():          # exclude symbols (".", etc.) and spaces
            continue
        key = ch.lower()
        if key in seen:               # discard duplicate letters
            continue
        seen.add(key)
        letters.append(ch)
    return letters


def insertion_sort(arr):
    """Sort a list A-Z (case-insensitive) using Insertion Sort.
    Returns a NEW list so the unsorted array stays unchanged."""
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j].lower() > key.lower():
            result[j + 1] = result[j]  # shift larger element to the right
            j -= 1
        result[j + 1] = key            # insert key in its correct position
    return result


if __name__ == "__main__":
    unsorted_array = build_unsorted_array(FULL_NAME)
    sorted_array = insertion_sort(unsorted_array)

    print("Full Name :", FULL_NAME)
    print("Unsorted  :", unsorted_array)
    print("Sorted    :", sorted_array)
