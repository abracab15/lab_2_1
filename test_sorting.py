import pytest
from sorting import merge_sort, quick_sort

# Тест 1: Звичайний список (MergeSort)
def test_merge_basic():
    assert merge_sort([5, 2, 9, 1]) == [1, 2, 5, 9]

# Тест 2: Список з дублікатами (QuickSort)
def test_quick_duplicates():
    assert quick_sort([3, 1, 3, 2]) == [1, 2, 3, 3]

# Тест 3: Вже відсортований список (MergeSort)
def test_merge_already_sorted():
    assert merge_sort([10, 20, 30]) == [10, 20, 30]

# Тест 4: Порожній список (QuickSort)
def test_quick_empty():
    assert quick_sort([]) == []

# Тест 5: Список з одного елемента (MergeSort)
def test_merge_single_element():
    assert merge_sort([42]) == [42]