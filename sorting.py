default_sort_function = lambda a, b : a if a <= b else b

def bubblesort(elements, comparison = default_sort_function):
    swapped = False
    is_sorted = False
    while not is_sorted:
        swapped = False
        for i in range(len(elements)-1):
            if comparison(elements[i],elements[i+1]) == elements[i+1]:
                swapped = True
                tmp = elements[i]
                elements[i] = elements[i+1]
                elements[i+1] = tmp
        if not swapped:
            is_sorted = True

def insertionsort(elements, comparison = default_sort_function):
    for i in range(len(elements)):
        j = i
        while j > 0 and comparison(elements[j-1],elements[j]) == elements[j]:
            tmp = elements[j]
            elements[j] = elements[j-1]
            elements[j-1] = tmp
            j = j-1

def selectionsort(elements, comparison = default_sort_function):
    for i in range(len(elements)):
        chosen_element = i
        for j in range(i,len(elements)):
            if comparison(elements[chosen_element],elements[j]) == elements[j]:
                chosen_element = j
        tmp = elements[chosen_element]
        elements[chosen_element] = elements[i]
        elements[i] = tmp

# Heapsort functions

def _heap_parent(n):
    if n == 0:
        return -1
    # Because the index of the first element is 0, we temporarily increase n by 1, then reduce the final result by 1
    return (n+1) // 2 - 1

def _heap_children(n):
    return 2*(n+1)-1, 2*(n+1)

# _bubble_down function compares a node with its two children, in order to check if it dominates them. If not, it swaps the node with the
# dominating child and calls _bubble_down again from the node's new position, until the node dominates both children or the limit is reached.
# By default the limit is the length of the heap, but it can be made smaller, to avoid interacting with elements outside the heap and
# already sorted
def _bubble_down(node, elements, comparison, limit = -1):
    # If no limit specified it is the length of the heap
    if limit == -1:
        limit = len(elements)
    children = _heap_children(node)
    # We determine which node dominates between the current node and its two children
    dominating_node = node
    if children[0] < limit and comparison(elements[dominating_node], elements[children[0]]) == elements[children[0]]:
        dominating_node = children[0]
    if children[1] < limit and comparison(elements[dominating_node], elements[children[1]]) == elements[children[1]]:
        dominating_node = children[1]
    # If the dominating node is not the current node, we swap it with one of its children. Then we call _bubble_down at the node's new position
    if dominating_node != node:
        tmp = elements[node]
        elements[node] = elements[dominating_node]
        elements[dominating_node] = tmp
        _bubble_down(dominating_node, elements, comparison, limit)

def _make_heap(elements, comparison):
    last_non_leaf = _heap_parent(len(elements)-1)
    for i in range(last_non_leaf,-1,-1):
        _bubble_down(i, elements, comparison)

def heapsort(elements, comparison = default_sort_function):
    reverse_sort = lambda a, b : a if comparison(a,b) == b else b
    _make_heap(elements, reverse_sort)
    # Choose the element from the root, exchange it with the last leaf (which puts it at the beginning of all sorted elements). This places
    # this element outside the heap. Then call _bubble_down starting at the root to reestablish the relation of dominance of the heap,
    # excluding the sorted elements at the end of the list
    for i in range(len(elements)-1, 0, -1):
        tmp = elements[0]
        elements[0] = elements[i]
        elements[i] = tmp
        _bubble_down(0, elements, reverse_sort, i)

# Mergesort functions

def _merge(elements, comparison, low, middle, high):
    merged_list = []
    left = low
    right = middle+1
    while left < middle+1 or right < high+1:
        if right >= high+1 or (left < middle+1 and comparison(elements[left], elements[right]) == elements[left]):
            merged_list.append(elements[left])
            left = left+1
        else:
            merged_list.append(elements[right])
            right = right+1
    print(merged_list)
    for i in range(len(merged_list)):
        elements[low+i] = merged_list[i]

def mergesort(elements, comparison = default_sort_function, low = 0, high = -1):
    if high == -1:
        high = len(elements)-1
    if low < high:
        middle = (low + high) // 2
        mergesort(elements, comparison, low, middle)
        mergesort(elements, comparison, middle+1, high)
        _merge(elements, comparison, low, middle, high)

# Quicksort functions

def _partition(elements, comparison, low, high):
    pivot = high # The last element of the sublist is the pivot
    first_after_pivot = low # The earliest element that, when sorted, appears after the pivot
    for i in range(low, high):
        if comparison(elements[i], elements[pivot]) == elements[i]:
            tmp = elements[i]
            elements[i] = elements[first_after_pivot]
            elements[first_after_pivot] = tmp
            first_after_pivot = first_after_pivot + 1
    # Place pivot between elements below and above it
    tmp = elements[pivot]
    elements[pivot] = elements[first_after_pivot]
    elements[first_after_pivot] = tmp
    pivot = first_after_pivot
    return pivot

def quicksort(elements, comparison = default_sort_function, low = 0, high = -1):
    if high == -1:
        high = len(elements)-1
    if low < high:
        p = _partition(elements, comparison, low, high)
        quicksort(elements, comparison, low, p-1)
        quicksort(elements, comparison, p+1, high)