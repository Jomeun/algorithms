h, w = map(int, input().split())
arr = list(map(int, input().split()))

left_max = [arr[0]]
for i in range(1, w):
    left_max.append(max(left_max[-1], arr[i]))

right_max = [arr[w-1]]
for i in range(w-2, -1, -1):
    right_max.append(max(right_max[-1], arr[i]))
right_max.reverse()

water = []
for i in range(0, w):
    water.append(min(left_max[i], right_max[i]) - arr[i])
     
        
    
        
    
    
    
print(sum(water))
