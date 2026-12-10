import random

numbers = []                     
for i in range(10):
    numbers.append(random.randint(1, 100))

even_numbers = []                
big_numbers = []                 
for n in numbers:
    if n % 2 == 0:
        even_numbers.append(n)
    if n > 50:
        big_numbers.append(n)

print(f"Исходный список: {numbers}")
print(f"Четные числа: {even_numbers}")
print(f"Числа больше 50: {big_numbers}")
