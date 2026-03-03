def reverseStrings(s):
    if len(s) == 1:

        return s[0]
    firstchar = s[0]
    return reverseStrings(s[1:]) + firstchar
s = "Abdullahi Ifty"
print(reverseStrings(s))