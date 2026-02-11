def busca_binaria(arr, n):
    left, right = 0, len(arr) - 1
    count = 0

    while left < right:
        count = count + 1
        mid = (left + right) // 2

        if arr[mid] == n:
            message(n, count)
            return mid

        if arr[mid] < n:
            left = mid + 1
        else:
            right = mid - 1

    return None

def message(n, count):
    print("Número " + str(n) + " encontrado no array")
    print(
        "Fora necessário "
        + str(count)
        + " passos para encontrar o número "
        + str(n)
        + " no array"
    )

arr = [2, 4, 6, 8, 10, 12, 13]
busca_binaria(arr, 8)


