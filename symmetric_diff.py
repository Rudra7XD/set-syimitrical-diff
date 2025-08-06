

def symmetric_diff_set(a, b):
    """Return the symmetric difference using set operations."""
    return list(set(a) ^ set(b))

def symmetric_diff_array(a, b):
    """Return the symmetric difference using only lists (arrays)."""
    return [x for x in a if x not in b] + [y for y in b if y not in a]

def main():
    arr1 = [1, 2, 3, 4, 5]
    arr2 = [4, 5, 6, 7, 8]
    print("Array 1:", arr1)
    print("Array 2:", arr2)
    print("Symmetric Difference (using set):", symmetric_diff_set(arr1, arr2))
    print("Symmetric Difference (using array):", symmetric_diff_array(arr1, arr2))

if __name__ == "__main__":
    main()
