x = int(input("Give me an integer SMALLER than or equal to 10 BUT greater than or equal to 5: "))

if x > 10:
    print("No, you picked a number too big")
elif x < 5:
    print("No, you picked a number too small")
else:
    print("Thank you")
