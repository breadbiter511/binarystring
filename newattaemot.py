letters = ["a","b","c","d","e","f","g","h","i","j","k"]

result = input("What letter would you like to search: ")

def binarysearch(arr, low, high, target):
    
    if low <= high:
        mid = (low + high) // 2
        
        if arr[mid] == target:
            return mid
        
        elif arr[mid] < target:
            return binarysearch(arr, mid + 1, high, target)
        
        else:
            return binarysearch(arr, low, mid - 1, target)
    
    else:
        return -1


index = binarysearch(letters, 0, len(letters)-1, result)

if index != -1:
    print("Letter found at index:", index)
else:
    print("Letter not found")