# take input from the user
num = int(input("Enter a number: "))

# initialize sum
sum = 0


x = num
totalDigits = 0;

while x > 0:
    totalDigits += 1    
    x //= 10 


# find the sum of the cube of each digit
temp = num
while temp > 0:
   digit = temp % 10    
   sum += digit ** totalDigits   
   temp //= 10

# display the result
if num == sum:
   print(num,"is an Armstrong number")
else:
   print(num,"is not an Armstrong number")

   
  