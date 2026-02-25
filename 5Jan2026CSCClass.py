months = {1 : "January", 2 : "February", 3 : "March", 4 : "April" , 5 : "May", 6 : "June", 7 : "July", 8 : "August", 9 : "September", 10 : "October", 11 : "November", 12 : "December"}

months_no = int(input("Enter any month number : "))
if months_no in months:
    print("The month is " + months[months_no])
else:
    print("Invalid. Enter a number within range 1 - 12.")