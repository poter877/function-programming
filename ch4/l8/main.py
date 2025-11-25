def sum_nested_list(lst):
    if len(lst) == 0 :
        return 0 
    i  = 0
    if type(lst[0]) == list:
        i += sum_nested_list(lst[0])
    if type(lst[0]) == int:
        i+= lst[0]
    return i + sum_nested_list(lst[1:])
