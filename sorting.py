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
        while j > 0 and comparison(elements[j],elements[j-1]) == elements[j]:
            tmp = elements[j]
            elements[j] = elements[j-1]
            elements[j-1] = tmp
            j = j-1

def selectionsort(elements, comparison = default_sort_function):
    for i in range(len(elements)):
        chosen_element = i
        for j in range(i,len(elements)):
            if comparison(elements[j],elements[i]) == elements[j]:
                chosen_element = j
        tmp = elements[chosen_element]
        elements[chosen_element] = elements[i]
        elements[i] = tmp

def heapsort(elements, comparison = default_sort_function):
    pass

def mergesort(elements, comparison = default_sort_function):
    pass

def quicksort(elements, comparison = default_sort_function):
    pass