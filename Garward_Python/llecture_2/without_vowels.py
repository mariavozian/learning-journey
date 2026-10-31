word = input("Input: ")

vowels = ['a', 'o', 'i', 'e', 'u']
output = []

for char in word.lower():
    if char not in vowels:
        output.append(char)
    
print(f"Output: {"".join(output)}")
    
    
