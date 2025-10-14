# Estrutura de Dados II — Prova Prática Corrigida 🧩

Este repositório contém os **exercícios corrigidos da prova prática** da disciplina **Estrutura de Dados II**, juntamente com a implementação do **algoritmo Merge Sort**.

---

## 🌀 Merge Sort

O **Merge Sort** é um algoritmo de ordenação eficiente baseado na técnica de **divisão e conquista**.  
Ele divide o vetor em duas metades, ordena cada uma delas recursivamente e depois mescla (merge) as duas metades de volta em uma única lista ordenada.

### Exemplo de execução
```python
lista = [38, 27, 43, 3, 9, 82, 10]
merge_sort(lista)
print(lista)
# Saída: [3, 9, 10, 27, 38, 43, 82]
