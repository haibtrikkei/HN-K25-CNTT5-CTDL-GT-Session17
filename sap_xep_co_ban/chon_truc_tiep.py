def selection_sort(a):
    for i in range(len(a)-1):
        k = i
        for j in range(i+1, len(a)):
            if a[j] < a[k]:
                k = j
        if k != i:
            a[i],a[k] = a[k],a[i]

arr = [2,5,3,6,4,6,3,0,1]
selection_sort(arr)

print("Danh sách sắp xếp tăng dần theo chọn trực tiếp: ")
for item in arr:
    print(item," ",end="")

print()