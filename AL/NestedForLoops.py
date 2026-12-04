total=0


rows = int(input("Enter number of rows"))
seats = int(input("Enter number of seats per row"))
for i in range(1,rows+1):
    for j in range (1,seats+1):
        print("seat is on row",i,"and seat",j)

print("total number of seats",row*seats)