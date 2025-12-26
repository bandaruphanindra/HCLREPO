def Solve (arr,n):
    arr.sort()
    ans = 2
    for i in arr:
        if(ans <= i):
            ans += 2
    return ans
arr = [3, 0, 2]
n = len(arr)
print(Solve(arr,n))