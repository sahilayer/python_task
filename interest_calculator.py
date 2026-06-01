principal = int(input("input your principal amount:"))
interest_rate = 3.5
time = float(input(" enter numbers of year:"))

interest =(principal * time * interest_rate) / 100

print("Interest for principal amount: ", principal, " at rate ", interest_rate, " percent for time ", time , " years is ", interest)

total = str(int( principal + interest ))
print(f"type of total is {type(total)}")

print(f"The total amount for pricipal {principal} and interest {interest} is {total}")


