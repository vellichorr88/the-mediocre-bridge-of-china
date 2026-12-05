def sum_of_lists(L):
    if len(L) == 0:
        return 0

    return L[0] + sum_of_lists(L[1:])

print(sum_of_lists([1, 2, 33333, 4]))

def int_to_str(int):
    if int//10 == 0:
        return str(int)
    return int_to_str(int//10) + str(int%10)  

a = (int_to_str(11118))


def nested_list_sum(L):
    sum = 0
    if len(L) == 1:
        if isinstance(L[0], int):
            return L[0]
        elif isinstance(L[0], list):
            return nested_list_sum(L[0])
    if isinstance(L[0], int):
        sum = L[0]
    elif isinstance(L[0], list):
        sum = nested_list_sum(L[0])

    return sum + nested_list_sum(L[1:])

print(nested_list_sum([1, 2, 3, [1, 2, 8]]))

def sum_of_series(n):
    
    if n == 0:
        return 0
    if n == 1:
        return 1
    return n + sum_of_series(n - 2)

print(sum_of_series(10))

def