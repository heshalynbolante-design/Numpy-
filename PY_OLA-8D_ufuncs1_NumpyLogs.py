import numpy as np

#input validation method
def get_integer_array_from_user(length):
    noOfElements = []
    for _ in range(length):
        while True:
            try:
                user_input = input("Please enter an integer: ")
                integer_value = int(user_input)
                noOfElements.append(integer_value)
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer.")
    return noOfElements


print("Numpy Logs")
arr = np.arange(1, 10)
print("Log at Base 2")
print(np.log2(arr))
print("Log at Base 10")
print(np.log10(arr))
print("Log at Base e")
print(np.log(arr))



a_length = 3
b_length = 3


print("\nEnter values for list arr1:")
arr1 = get_integer_array_from_user(a_length)
print("\nEnter values for list arr2:")
arr2 = get_integer_array_from_user(b_length)

#Summation Over an Axis
newarr1 = np.sum([arr1, arr2], axis=1)
print("\nSum Over an Axis: ",newarr1)

#Cummulative Sum
newarr = np.cumsum([arr1, arr2])
print("Cummulative Sum: ",newarr)
