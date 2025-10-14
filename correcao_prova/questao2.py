def selection_sort_inverso(array):
    n = len(array)
    for i in range(n - 1, 0, -1):
        max_index = 0
        for j in range(1, i + 1):
            if array[j] > array[max_index]:
                max_index = j
        if max_index != i:
            array[i], array[max_index] = array[max_index], array[i]

lista_exemplo = [11, 4, 30, 22, 7, 26]
selection_sort_inverso(lista_exemplo)
print(lista_exemplo)