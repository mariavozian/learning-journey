while True:
    try:
        num = input("Fraction: ")
        nums = num.split('/')

        x = int(nums[0])
        y = int(nums[1])

        if x / y == 1:
            print("F")
        elif x / y == 0:
            print("E")
        else:
            percent = round((x / y) * 100)
            print(f"{percent}%")
            
        break

    except (ValueError, ZeroDivisionError, IndexError):
        pass




    


