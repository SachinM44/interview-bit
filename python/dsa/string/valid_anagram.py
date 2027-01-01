# a n a g r a m so u mean u needed have the same chars
name_1 = "garagaa"
name_2 = "gagraa"


# this is the not optionsed approch , 0(n log n)
def checkItsAnagram(string1, string2):
    if sorted(string1) == sorted(string2):
        return True
    return False


print(checkItsAnagram(name_1, name_2))

# okay now lets get the optionsed oe
