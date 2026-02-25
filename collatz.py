def collatz(number):
    if number % 2 == 0:
        print(number // 2, end=' ')
        return number // 2
    elif number % 2 == 1:
        print(number * 3 + 1, end=' ')
        return 3 * number + 1
try:
    num = int(input("Type any integer: "))
    while num != 1:
     num = collatz(num)
except ValueError:
   print("You must enter an integer!")
    
