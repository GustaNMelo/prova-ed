def insertion_sort(array):
    n = len(array)
    for i in range(1, n):
        chave = len(array[i])
        valor_chave = array[i]
        j = i - 1
        while j >= 0 and len(array[j]) > chave:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = valor_chave

array = ['Ana', 'Roberto', 'Beatriz', 'Daiana', 'Júnio', 'João', 'Lu']
print(f'Antes da ordenação: {array}')
insertion_sort(array)
print(f'Depois da ordenação: {array}')
