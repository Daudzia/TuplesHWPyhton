def tuple_product(t):
    result = 1
    for num in t:
        result *= num
    return result

numbers = (1, 2, 3, 4)
print(tuple_product(numbers))