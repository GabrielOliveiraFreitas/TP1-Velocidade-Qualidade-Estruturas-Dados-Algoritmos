def bubbleSort(self):
    esquerda = 0
    direita = self.__nItems - 1

    while esquerda < direita:
        # 1. Passada para a DIREITA: Empurra o MAIOR para o final
        for inner in range(esquerda, direita):
            if self.__a[inner] > self.__a[inner + 1]:
                self.swap(inner, inner + 1)

        # O maior item já está na posição correta, encolhemos a fronteira direita
        direita -= 1

        # 2. Passada para a ESQUERDA: Puxa o MENOR para o início
        for inner in range(direita, esquerda, -1):
            if self.__a[inner] < self.__a[inner - 1]:
                self.swap(inner, inner - 1)

        # O menor item já está na posição correta, encolhemos a fronteira esquerda
        esquerda += 1