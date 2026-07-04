#Integer to Roman Number
def int_to_roman(num):
    
    values = [                  
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4, 1
    ]                               #storing DIfferent Values

    symbols = [
        "M", "CM", "D", "CD",
        "C", "XC", "L", "XL",
        "X", "IX", "V", "IV", "I"
    ]                               #storing different symbols respctive of numbers

    result = ""

    for i in range(len(values)):        #we are iterating values list, for to check num

        while num >= values[i]:         #checking the num is greater than which value number.
            result += symbols[i]        #storing the symbol with respective of values(i), where it is greater or equal
            num -= values[i]            #subtracting the values(i) from num

    return result


print(int_to_roman(3749))
print(int_to_roman(58))
print(int_to_roman(1994))