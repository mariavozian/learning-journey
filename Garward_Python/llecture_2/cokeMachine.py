price = 50
print(f"Amount Due: {price}")

while True:
    ins_cor = int(input("Insert Coin: "))
    if ins_cor == 50 or ins_cor == 25 or ins_cor == 10 or ins_cor == 5:
        amount_due = price - ins_cor
        price = amount_due
        if amount_due == 0:
            print("Change Owed: 0")
            break
        else:
            print("Amount Due: ", amount_due)

       





