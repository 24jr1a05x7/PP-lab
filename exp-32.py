Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> import re
s = input("Enter a string: ")
pattern = r'^[a-z]$|^([a-z]).*\1$'
"""
^[a-z]$ → matches a single lowercase letter (start and end are same automatically)
^([a-z]).*\1$ →
([a-z]) → captures first lowercase letter
.* → any characters in between
\1 → same character at the end
"""
if re.match(pattern, s):
    print("String starts and ends with the same character.")
else:
    print("String does NOT start and end with the same character.")
