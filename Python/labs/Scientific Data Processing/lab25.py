print("==================================================")
print("             SCIENTIFIC DAATA PROCESSING          ")
print("==================================================")
import numpy as np
n= int(input("How many readings do you want to enter?"))
readings=[]
for i in range(n):
    value= float(input(f"Enter reading {i+1}:"))
    readings.append(value)
arr = np.array(readings)
baseline = np.zeros(n)

print("-----Array Details----")
print("Original Readings:",arr)
print("Dimensions(ndim):",arr.ndim)
print("Shape:",arr.shape)
print("Total Items(Size):",arr.size)
print("Data Type:",arr.dtype)
print("Baseline(zeros):",baseline)

print("---Adjust Reading---")
offset = float(input("Enter adjustment value to add(e.g.,2.5):"))
adjusted_add = arr + offset
scalling_factor= float(input("Enter multiplier value to scale(e.g., 1.5):"))
multiplier_value= adjusted_add * scalling_factor
print("---Adjusted Arrays---")
print("After adding:", adjusted_add)
print("After multiplying:",multiplier_value)