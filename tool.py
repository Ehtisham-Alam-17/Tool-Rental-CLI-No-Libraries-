comments = {}
offshelf = {}
stock = {}
cart = {}
tools_name_a = []
tools_name_r = []
while True:
    print("---------------------------------------")
    print("Welcome sir please identify yourself...")
    print("---------------------------------------")
    print("1. Customer..")
    print("2. Staff member..")
    print("3. Exit..")
    print("---------------------------------------")
    x = input()
    try:
        op = int(x)
    except:
        print("Invalid number! Please type a valid number...")
        continue
    if op == 1:
        print("Hello")
    elif op == 2:
        print("Hello")
    elif op == 3:
        print("Thanks for visiting sir...")
        break
    else:
        print("Invalid number! Please type a valid number...")
        continue