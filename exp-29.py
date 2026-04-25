Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> def nearly_equal(a, b):
    # If length difference is more than 1 → not possible
    if abs(len(a) - len(b)) > 1:
        return False

    i = j = 0
    count = 0  # number of mutations

    while i < len(a) and j < len(b):
        if a[i] != b[j]:
            if count == 1:
                return False
            count += 1

            # If lengths are same → replacement
            if len(a) == len(b):
                i += 1
                j += 1
            # If a is longer → deletion in b / insertion in a
            elif len(a) > len(b):
                i += 1
            # If b is longer → deletion in a / insertion in b
            else:
                j += 1
        else:
            i += 1
            j += 1

    # If there is an extra character at the end
    if i < len(a) or j < len(b):
        count += 1

    return count == 1
