num = int(input("What's your number? "))
pow_sum = 0
n = num
digits = len(str(num))

while n > 0:
    digit = n % 10
    pow_sum += digit ** digits
    n = n // 10

if pow_sum == num:
    print("It's an Armstrong number.")
else:
    print("Not an Armstrong number.")

print("Calculated sum:", pow_sum)
print("Original number:", num)