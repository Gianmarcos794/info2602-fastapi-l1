primeNumbers = []
i = 1

while len(primeNumbers) <= 100:
    isPrime = True
    for j in range(2, i):
        if i % j == 0:
            isPrime = False
            break
    if isPrime:
        primeNumbers.append(i)
    i += 1

primeNumbers.remove(1)

sum = 0
print(len(primeNumbers))
for prime in primeNumbers:
    sum = sum + prime
    
    
print(sum)    