number=int(input("enter a number"))
list=[int(digit) for digit in str(number)]
print(list)
power=len(list)
print(power)
armstrong = sum(d** power for d in list)
print(armstrong)

    
