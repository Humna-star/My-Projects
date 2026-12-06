import numpy as np

a = np.arange(16, dtype=np.float64).reshape(4, 4)
print("First Array:")
print(a)
print("\n")

b = np.array([100,200,300,400])
print("Second Array:")
print(b)
print("\n")

print("Third Array:")
print("Add the two arrays:")
print(np.add(a, b))
print("\n")

print("Fourth Array:")
print("Subtract the two arrays:")
print(np.subtract(a, b))
print("\n")

print("Fifth Array:")
print("Multiply the two arrays:")
print(np.multiply(a, b))
print("\n")

print("Sixth Array:")
print("Divide the two arrays:")
print(np.divide(a, b))
print("\n")

print("Seventh Array:")
print("Square root of the first array:")
print(np.sqrt(a))
print("\n")

print("Eighth Array:")
print("Square root of the second array:")
print(np.sqrt(b))
print("\n")