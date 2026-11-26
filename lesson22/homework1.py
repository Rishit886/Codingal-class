
max_value = int(input("Enter a number: "))
odd_numbers = [i for i in range(max_value) if i % 2 == 1 and i < max_value ]
print(odd_numbers)
odd_numbers2 = [i for i in range(100) if i % 2 == 1 and i > max_value]
print(odd_numbers2)