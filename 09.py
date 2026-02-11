# Algoritmo bubble sort, percorre todo o array várias vezes e compara com
# o elemento posterior, se o elemento atual do loop for maior que o seu
# elemento posterior então os mesmos trocam de posição (swap), como uma
# bolha subindo na água. O algoritmo está sendo usado para uma ordenação crescente
# (do menor para o maior).
def bubble_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

# Neste exemplo as cartas são representadas por números
arr = [13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
result = bubble_sort(arr)
print(result)

arr2 = [10, 1, 11, 13, 9, 8, 7, 6, 5, 2, 3, 4, 12]
result2 = bubble_sort(arr2)
print(result2)

arr3 = [7, 5, 45, 40, 10, 0, 1, -10]
result3 = bubble_sort(arr3)
print(result3)