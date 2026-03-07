def first_diff(s1, s2):
    
    min_length = min(len(s1), len(s2))
    
    
    for i in range(min_length):
        if s1[i] != s2[i]:
            return i  
    
    if len(s1) != len(s2):
        return min_length
    
    
    return -1



s1 = input("Enter String1: ")
s2 = input("Enter String2: ")

result = first_diff(s1, s2)

if result == -1:
    print("Strings are identical")
else:
    print("Strings are different at first location is", result)
