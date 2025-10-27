arr = [2,1,2,3,2]

def reverse_arr(arr: list[int]) -> list[int]:
    length: int = len(arr)

    st_index: int = 0
    end_index: int = length - 1

    while st_index < end_index:
        tmp: int = arr[st_index]
        arr[st_index] = arr[end_index]
        arr[end_index] = tmp
        st_index = st_index + 1
        end_index = end_index - 1
    return arr


print(reverse_arr(arr))