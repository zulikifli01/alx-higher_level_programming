#!/usr/bin/python3
def complex_delete(a_dictionary, value):
    return {k: v for k, v in a_dictionary.items() if v != value}

'''def complex_delete(a_dictionary, value):
    for k,v in a_dictionary.items():
        if v == 'C':
            del a_dictionary[k]'''

'''def complex_delete(a_dictionary, value):
    for key, value in a_dictionary.items():
        if value == 'C':
            a_dictionary.pop(key)
    return a_dictionary'''
