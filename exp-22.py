Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> 
KeyboardInterrupt
>>> def emails_to_string(filename):
    with open(filename, 'r') as file:
        emails = [line.strip() for line in file if line.strip()]
    
    result = ";".join(emails)
    return result

# Example usage
filename = input("Enter file name: ")
output = emails_to_string(filename)
print("Output:", output)
