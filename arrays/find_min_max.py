arr =[1,2,3,4,4,5]

def find_min_max(arr: list[int]) -> tuple[int, int]:
    min = 9999999999
    max = -999999999

    length: int = len(arr)

    st_index: int = 0

    while st_index < length:
        if min > arr[st_index]:
            min = arr[st_index]
        
        if max < arr[st_index]:
            max = arr[st_index]
        
        st_index = st_index + 1
    
    return (min, max)


print(find_min_max(arr))