def bubble_sort(array):
    n = len(array)
    for i in range(n - 1):
        flag = False
        for j in range(n - 1 - i):
            if(array[j] > array[j + 1]):
                array[j], array[j + 1] = array[j + 1], array[j]
                flag = True
        if not flag:
            return
        
def inserir_ordenado(array, x):
    bubble_sort(array)
    n = len(array)
    for i in range(n):
        if(array[i] >= x):
            array.insert(i, x)
            return
    array.append(x)

lista_vazia = []
inserir_ordenado(lista_vazia, 7)
print(f'Inserindo número 7 em lista vazia: {lista_vazia}')
print('')

lista_num_menor = [4, 5, 6, 7, 8, 10]
print(f'Lista original: {lista_num_menor}')
inserir_ordenado(lista_num_menor, 2)
print(f'Inserindo número 2: {lista_num_menor}')
print('')

lista_num_maior = [4, 5, 6, 7, 8, 10]
print(f'Lista original: {lista_num_maior}')
inserir_ordenado(lista_num_maior, 19)
print(f'Inserindo número 19: {lista_num_maior}')
print('')

lista_num_existente = [2, 3, 4, 5, 6, 8]
print(f'Lista original: {lista_num_existente}')
inserir_ordenado(lista_num_existente, 5)
print(f'Inserindo número 5: {lista_num_existente}')