print("Half pyramid pattern of stars: ")
r=int(input("Enter the number of rows: "))
for i in range(r):
    for j in range(i+1):
        print("* ", end="")
    print()