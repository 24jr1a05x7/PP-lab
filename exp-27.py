Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> class ReverseWords:
    def reverse(self, text):
        words = text.split()          # split into words
        reversed_words = words[::-1]  # reverse list of words
        return " ".join(reversed_words)
