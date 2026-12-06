import numpy as np
data_type = [('name', 'S15'), ('class', int), ('height', float)]
student_details = [
    ('Alice', 5, 160.0),
    ('Bob', 6, 170.0),
    ('Charlie', 5, 165.0)
]
student_array = np.array(student_details, dtype=data_type)
print("Original Array:")
print(student_array)
print("\nSorted Array by Height:")
print(np.sort(student_array, order='height'))