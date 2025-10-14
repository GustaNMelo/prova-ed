def merge_sort(array):
    
    """
    O Merge Sort é um algoritmo de ordenação que segue o paradigma de divisão e conquista.
    Ele funciona dividindo o vetor em partes menores, ordenando essas partes e depois unindo-as
    (mesclando) de volta em uma lista final ordenada.
    """

    # Caso base: se o vetor tiver 1 elemento, ele já está ordenado
    if len(array) > 1:
        # Encontra o índice do meio para dividir o vetor
        meio = len(array) // 2
        esquerda = array[:meio]
        direita = array[meio:]

        # Ordena recursivamente cada metade
        merge_sort(esquerda)
        merge_sort(direita)

        # Índices de controle
        i = j = k = 0

        # Intercala os elementos das duas metades ordenadas
        while i < len(esquerda) and j < len(direita):
            if esquerda[i] < direita[j]:
                array[k] = esquerda[i]
                i += 1
            else:
                array[k] = direita[j]
                j += 1
            k += 1

        # Adiciona os elementos restantes (se houver)
        while i < len(esquerda):
            array[k] = esquerda[i]
            i += 1
            k += 1

        while j < len(direita):
            array[k] = direita[j]
            j += 1
            k += 1

# ------------------------------------------------------------
# Exemplo de execução do Merge Sort
# ------------------------------------------------------------
if __name__ == "__main__":
    lista = [38, 27, 43, 3, 9, 82, 10]
    print("Lista original:", lista)
    merge_sort(lista)
    print("Lista ordenada com Merge Sort:", lista)
