import sys
if len(sys.argv) > 1:
    array = []
    for i in range(1, len(sys.argv)):
        array.append(int(sys.argv[i]))
else:
    array = [1, 2, 3, 9, 7, 10, 5]
sum_elements = sum(array)
avg_elements = sum_elements / len(array)

print("Sum of elements:", sum_elements)
print("Average of elements:", avg_elements)
