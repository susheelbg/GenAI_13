a=[1,3,4,'k',5]
a = [1, 3, 4, 'k', 5]

integers = []
strings = []

for item in a:
    if isinstance(item, int):
        integers.append(item)
    elif isinstance(item, str):
        strings.append(item)

print("Integers:", integers)
print("Strings:", strings)
print(isinstance(5, int))       # Output: True (5 is an integer)
print(isinstance("hello", int)) # Output: False ("hello" is a string, not an int)
print(isinstance("hello", str)) # Output: True (It is a string)