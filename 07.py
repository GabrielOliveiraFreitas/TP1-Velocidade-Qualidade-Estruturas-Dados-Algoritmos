# A complexidade de tempo da função é de O(N),
# pois a mesma é linear, ou seja, pecorre todo o array
# efetuando a comparação (array[i].startswith('a'))
def selectAStrings(array):
    new_array = []

    for i in range(len(array)):
        if array[i].startswith('a'):
            new_array.append(array[i])

    return new_array

array = ["abacaxi", "banana", "amora", "laranja", "abacate", "uva"]
result = selectAStrings(array)
print(result)