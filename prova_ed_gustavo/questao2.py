def selection_sort_inverse(array):
    n = len(array)
    for i in range(n - 1):
        max_index = i
        for j in range(i + 1, n):
            if(array[j] > array[max_index]):
                max_index = j
        if(max_index != i):
            array[i], array[max_index] = array[max_index], array[i]

lista_exemplo = [11,4, 30, 22, 7, 26]
selection_sort_inverse(lista_exemplo)
print(lista_exemplo)
