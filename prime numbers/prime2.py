def is_prime(num):
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    
    for i in range(3, num , 2):
        if num % i == 0:
            return False
    return True

prime_numbers = []
i = 2

while len(prime_numbers) < 100:
    if is_prime(i):
        prime_numbers.append(i)
    i += 1
    
total_sum = sum(prime_numbers)
print(len(prime_numbers))   
print(total_sum)