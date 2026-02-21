N = int(input("N sonni kiriting: "))

prime_numbers = []

for num in range(2, N + 1):
    is_prime = True
    for devisor in range(2, num):
        if num % devisor == 0:
            is_prime = False
            break
    if is_prime:
        prime_numbers.append(num)

print(*prime_numbers)