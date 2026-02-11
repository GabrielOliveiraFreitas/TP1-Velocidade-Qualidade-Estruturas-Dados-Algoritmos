def busca_linear(arr, n):
    count = 0
    for i in range(len(arr)):
        count += 1
        if arr[i] == n:
            print("Número " + str(n) + " encontrado no array")
            print(
                "Fora necessário "
                    + str(count)
                + " passos para encontrar o número "
                    + str(n)
                + " no array"
            )

arr = [2, 4, 6, 8, 10, 12, 13]
busca_linear(arr, 8)