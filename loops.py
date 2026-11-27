# for loop

for i in range(1,11):
    print(f"Welcome to my shop!customer {i} ")


customers=["Angel", "Eric", "Alex"]
for c in customers:
    print(f"Welcome to my shop! {c} ")
# calculate expense that you bought
# bread ksh90
# milk ksh120
# sugar ksh160
my_shopping=[90,120,160]
total=0
for m in my_shopping:
    total=total+m
print(f"My total shopping cost is {total}")    

# having 5 customers each paying 100. create a script to get the total

total=0
for num in range(1,6):
    total=total+100
print(f"Total money collected: ksh {total}")

# while loop
x=0
while x<=0:
    print(f"Loops {x}")
    x+=2

# imagine wanting to save starting 0 balance, and save 100 daily until 1000
money=0
while money<1000:
    money=money+100
    # money+=100
    print(f"Money Saved! {money}")
print(f"Congratulations! You've reached your target!")    