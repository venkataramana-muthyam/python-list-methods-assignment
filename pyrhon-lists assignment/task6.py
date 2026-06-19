#Finally, use the clear method to empty the list and verify that it is empty by printing its length.

numbers=[]
for i in range(1,11):
    numbers.append(i)
numbers.clear()
print(numbers)