Python 3.7.0 (v3.7.0:1bf9cc5093, Jun 27 2018, 04:06:47) [MSC v.1914 32 bit (Intel)] on win32
Type "copyright", "credits" or "license()" for more information.
>>> def convert_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

with open("temps.txt", "r") as infile, open("ftemps.txt", "w") as outfile:
    for line in infile:
        line = line.strip()
        if line:  # skip empty lines
            c = float(line)
            f = convert_to_fahrenheit(c)
            outfile.write(str(f) + "\n")

print("Conversion completed! Check ftemps.txt")
