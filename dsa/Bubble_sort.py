while True:
    arr = list(map(int, input("Enter the 7 Number Only :").split()))
    if len(arr) == 7:
        break
    print(f"Error : you entered {len(arr)} numbers. Please enter exactly 7.")

s = len(arr)
for i in range(s-1):
    for j in range(s-1-i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
print(arr)