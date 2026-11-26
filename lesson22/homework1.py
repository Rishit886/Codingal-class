max_value = int(input("Enter a number: "))
odd_numbers = [i for i in range(max_value) if i % 2 !=0 and i < max_value]
print("Odd numbers below",max_value, "are:", odd_numbers)
odd_numbers2 = [i for i in range(max_value+100) if i % 2 !=0 and i > max_value]
print("Odd numbers above", max_value,"are:", odd_numbers2)

fruits = ["mango", "chikoo", "guava","apple","banana" ]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]
print("Original fruits", fruits)
print("Capitalized fruits", capitalized_fruits)