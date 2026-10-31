def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")



def is_valid(s):
    num = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    
    if (s[0:1] not in num) and (2 <= len(s) <= 6) and (s[-1] not in num and s[2:-2] not in num):
        return True
    
    
  
main()