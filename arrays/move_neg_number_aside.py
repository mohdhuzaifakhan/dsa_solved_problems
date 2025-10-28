arr =[1,2,2,3,-8,7,-7,-1,3,-4]


def move_neg_num_aside(arr):
    pos_index: int = 0
    neg_index: int = len(arr) -1

    while pos_index < neg_index:
        if arr[pos_index] > 0:
            pos_index = pos_index + 1
        
        if arr[neg_index] < 0:
            neg_index = neg_index - 1
        
        if arr[pos_index] < 0 and arr[neg_index] > 0:
            tmp = arr[pos_index]
            arr[pos_index] = arr[neg_index]
            arr[neg_index] = tmp
            pos_index = pos_index + 1
            neg_index = neg_index - 1
    return arr


print(move_neg_num_aside(arr=arr))
    
