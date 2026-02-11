# A complexidade do algoritmo é de O(log N) onde N é o parâmetro (quantidade_graos)
# dentro da comparação while (graos_no_quadrado < quantidade_graos) estamos
# dobrando o valor de graos_no_quadrado para cada quadrado pecorrido.
def xadrez(quantidade_graos):
    quadrado = 1
    graos_no_quadrado = 1

    while graos_no_quadrado < quantidade_graos:
        graos_no_quadrado *= 2
        quadrado += 1

    return quadrado

result = xadrez(16)
print(result)