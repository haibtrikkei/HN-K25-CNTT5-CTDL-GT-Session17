def bubble_sort(a):
    for i in range(len(a)-1,0,-1):
        for j in range(i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]

arr = [2,5,3,6,4,6,3,0,1]
bubble_sort(arr)

print("Danh sách sắp xếp tăng dần theo nổi bọt: ")
for item in arr:
    print(item," ",end="")

print()