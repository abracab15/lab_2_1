import random
import time
import sys

# Збільшуємо ліміт рекурсії для роботи з великими масивами в QuickSort
sys.setrecursionlimit(20000)

def merge_sort(arr):
    """Реалізація алгоритму MergeSort. Складність O(n log n)."""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    """Реалізація алгоритму QuickSort. Середня складність O(n log n)."""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def run_demonstration():
    # Генерація 20 випадкових значень для демонстрації
    sample_data = [random.randint(1, 100) for _ in range(20)]
    
    print("--- РЕЗУЛЬТАТИ ВИКОНАННЯ АЛГОРИТМІВ (20 значень) ---")
    
    # Демонстрація MergeSort
    print("\nMergeSort:")
    print("До сортування:    ", *(sample_data))
    print("Після сортування: ", *(merge_sort(sample_data.copy())))
    
    # Демонстрація QuickSort
    print("\nQuickSort:")
    print("До сортування:    ", *(sample_data))
    print("Після сортування: ", *(quick_sort(sample_data.copy())))
    print("-" * 50)

def run_time_test():
    # Замір часу для 10 000 випадкових цілих чисел
    size = 10000
    large_data = [random.randint(1, 100000) for _ in range(size)]
    
    print(f"\n--- ЗАМІР ЧАСУ ({size} елементів) ---")
    
    # MergeSort time
    start = time.time()
    merge_sort(large_data.copy())
    print(f"MergeSort: {time.time() - start:.4f} секунд")
    
    # QuickSort time
    start = time.time()
    quick_sort(large_data.copy())
    print(f"QuickSort: {time.time() - start:.4f} секунд")

if __name__ == "__main__":
    run_demonstration()
    run_time_test()