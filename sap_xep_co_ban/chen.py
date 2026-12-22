def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i-1
        while j>=0 and key<a[j]:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key

arr = [2,5,3,3,4,6,3,2,1]
insertion_sort(arr)

print("Danh sách sắp xếp tăng dần theo chen: ")
for item in arr:
    print(item," ",end="")

print()