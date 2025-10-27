import time
myTime=int(input("enter the time in seconds"))
for x in range(1,myTime+1):
    time.sleep(1)
    print("the clock ticks")
if x==myTime:
    print("TIMES UP")
