print("simple calculator")
while True:
    num1 = float(input("enter first number: "))
    num2 = float(input("enter second number: "))
    op = input("choose operation(+, -, *, /) or type 'exit,: ").strip()

    if op == "exit":
       print("calculator is closed")
       break
       print("choose operation:")
       print("+ for addition")
       print("- for subtraction")
       print("* for multiplication")
       print("% for division")


    if op =="+":
       print("result:",num1 + num2)
    elif op == "-":
       print("result:",num1 - num2)
    elif op =="*":
        print("result:",num1 * num2)
    elif op =="%":
        print("result:",num1 % num2)
    elif op == "/":
        if num2 == 0:
            print("cannot divide by zero")
        else:
            print("result:", num1/num2)
    else:
        print("Invalid operator")