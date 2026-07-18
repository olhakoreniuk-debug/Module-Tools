def double(value):
    return value * 2


result = double("22")

print(result)
print(type(result))
print('The string "22" is repeated twice because * repeats strings in Python.')
def broken_double(number):
    return number * 3


print(broken_double(10))
print("The bug is that broken_double multiplies by 3, so it triples the number instead of doubling it.")
print("To fix it, the function should return number * 2.")