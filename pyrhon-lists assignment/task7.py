# Apply the reverse method to reverse the order of the numbers in the list.
numbers=[]
for i in range(1,11):
    numbers.append(i)
numbers.insert(0,0)
numbers.sort(reverse=True)
print(numbers)