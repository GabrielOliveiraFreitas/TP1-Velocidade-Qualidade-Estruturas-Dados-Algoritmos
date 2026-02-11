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
arr = ["melancia", "abacaxi", "laranja", "banana", "uva", "morango", "cereja"]
result = bubble_sort(arr)
print(result)

arr2 = ["python", "c", "java", "assembly", "rust", "typescript", "fortran", "swift", "go"]
result2 = bubble_sort(arr2)
print(result2)

arr3 = ["frodo", "gandalf", "aragorn", "legolas", "gimli", "sauron", "boromir", "galadriel", "saruman", "elrond"]
result3 = bubble_sort(arr3)
print(result3)