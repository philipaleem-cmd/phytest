nums = range(1000, 3001) #stores the range of numbers in the variable

def is_prime(num): #this function takes a single number
    for x in range(2, num): #for x in range 2 and the single number
        if (num%x) == 0: #if the number has no remainder it returns false which is not stored in primes
            return False
    return True

primes=list(filter(is_prime, nums))

print(primes)