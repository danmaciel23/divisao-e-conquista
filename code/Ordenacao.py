import random
import time
import tracemalloc

# -------------------------------
# MERGESORT COM MEDIÇÃO DE MEMÓRIA
# -------------------------------

def merge_sort(arr):
    """Implementação clássica do MergeSort (Divisão e Conquista)."""
    if len(arr) > 1:
        meio = len(arr) // 2
        esquerda = arr[:meio]
        direita = arr[meio:]

        # Recursão
        merge_sort(esquerda)
        merge_sort(direita)

        i = j = k = 0
        # Mesclagem ordenada das duas metades
        while i < len(esquerda) and j < len(direita):
            if esquerda[i] < direita[j]:
                arr[k] = esquerda[i]
                i += 1
            else:
                arr[k] = direita[j]
                j += 1
            k += 1

        # Copia o restante dos elementos
        while i < len(esquerda):
            arr[k] = esquerda[i]
            i += 1
            k += 1
        while j < len(direita):
            arr[k] = direita[j]
            j += 1
            k += 1
    return arr


def executar_mergesort(tamanho):
    """Executa o MergeSort com vetor aleatório e mede tempo + memória."""
    vetor = [random.randint(1, 1000000) for _ in range(tamanho)]
    
    tracemalloc.start()
    inicio = time.time()
    merge_sort(vetor)
    tempo_total = time.time() - inicio
    memoria_atual, memoria_pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"\n===== MERGESORT =====")
    print(f"Tamanho do vetor: {tamanho}")
    print(f"Tempo total: {tempo_total:.6f} segundos")
    print(f"Uso de memória (pico): {memoria_pico / 1024:.2f} KB")

# -------------------------------
# QUICKSORT COM MEDIÇÃO DE MEMÓRIA
# -------------------------------

def quick_sort(arr):
    """Implementação clássica do QuickSort (Divisão e Conquista)."""
    if len(arr) <= 1:
        return arr
    else:
        pivo = arr[len(arr) // 2]
        menores = [x for x in arr if x < pivo]
        iguais = [x for x in arr if x == pivo]
        maiores = [x for x in arr if x > pivo]
        return quick_sort(menores) + iguais + quick_sort(maiores)


def executar_quicksort(tamanho):
    """Executa o QuickSort com vetor aleatório e mede tempo + memória."""
    vetor = [random.randint(1, 1000000) for _ in range(tamanho)]
    
    tracemalloc.start()
    inicio = time.time()
    quick_sort(vetor)
    tempo_total = time.time() - inicio
    memoria_atual, memoria_pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"\n===== QUICKSORT =====")
    print(f"Tamanho do vetor: {tamanho}")
    print(f"Tempo total: {tempo_total:.6f} segundos")
    print(f"Uso de memória (pico): {memoria_pico / 1024:.2f} KB")

# -------------------------------
# EXECUÇÃO PELO USUÁRIO
# -------------------------------

if __name__ == "__main__":
    print("Comparação entre MergeSort e QuickSort com medição de tempo e memória.\n")
    tamanho = int(input("Digite o tamanho do vetor a ser gerado: "))

    executar_mergesort(tamanho)
    executar_quicksort(tamanho)
