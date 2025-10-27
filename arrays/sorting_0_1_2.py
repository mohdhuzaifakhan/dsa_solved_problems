arr: list[int] = [1,1,2,0,0,0]

def sort_zero_one_two(arr: list[int]) -> list[int]:
    map: dict[int,int] = {
        0:0,1:0,2:0
    }

    for item in arr:
        map[item] = map[item] + 1
    
    index = 0
    for key , value in map.items():
        while value != 0:
            arr[index] = key
            index = index + 1
            value = value - 1
    return arr  

print(sort_zero_one_two(arr))
    


