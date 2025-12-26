def largest( arr):
        # code here
        maxi=0
        for i in range (len(arr)):
            if maxi<arr[i]:
                maxi=arr[i]
        return maxi
arr=list(map(int,input().split()))
print(largest(arr))










