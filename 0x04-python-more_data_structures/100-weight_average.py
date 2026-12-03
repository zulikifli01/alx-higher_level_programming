def weight_average(my_list=[]):
    result = tuple(my_list)
    if not result:
        print("Tuple is empty - no average to compute.")
        return
    if not all(isinstance(x, my_list) for x in result):
        print("Tuple is must contain only numerical values")
        return
