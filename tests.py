import unittest
from sorting import bubblesort, insertionsort, selectionsort, heapsort, mergesort, quicksort, default_sort_function

def test_all_sorts(unsorted, sorted_list, comparison = default_sort_function):
    new_unsorted = unsorted.copy()
    bubblesort(new_unsorted, comparison)
    assert new_unsorted == sorted_list
    new_unsorted = unsorted.copy()
    insertionsort(new_unsorted, comparison)
    assert new_unsorted == sorted_list
    new_unsorted = unsorted.copy()
    selectionsort(new_unsorted, comparison)
    assert new_unsorted == sorted_list
    new_unsorted = unsorted.copy()
    heapsort(new_unsorted, comparison)
    assert new_unsorted == sorted_list
    new_unsorted = unsorted.copy()
    mergesort(new_unsorted, comparison)
    assert new_unsorted == sorted_list
    new_unsorted = unsorted.copy()
    quicksort(new_unsorted, comparison)
    assert new_unsorted == sorted_list
    

class TestCases(unittest.TestCase):

    def test1(self):
        unsorted = []
        sorted_list = []
        test_all_sorts(unsorted, sorted_list)

    def test2(self):
        unsorted = [1]
        sorted_list = [1]
        test_all_sorts(unsorted, sorted_list)

    def test3(self):
        unsorted = [1,2,3,4,5]
        sorted_list = [1,2,3,4,5]
        test_all_sorts(unsorted, sorted_list)

    def test4(self):
        unsorted = [5,4,3,2,1]
        sorted_list = [1,2,3,4,5]
        test_all_sorts(unsorted, sorted_list)

    def test5(self):
        unsorted = [3,1,4,5,2]
        sorted_list = [1,2,3,4,5]
        test_all_sorts(unsorted, sorted_list)

if __name__ == '__main__':
    unittest.main()