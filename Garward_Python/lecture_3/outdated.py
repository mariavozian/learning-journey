month = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:

    item = input("Date: ").split()
    key = item[0]

    if key in month:
        print(f"{month[key]}")

    if item.split('/'):
        print(f"{item[2]:item[0]}, sep='-")

    

    

