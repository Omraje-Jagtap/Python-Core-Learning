'''Task:

 - You are given a string, and you have to validate whether it's a valid Roman numeral. 
   If it is valid, print True. Otherwise, print False. Try to create a regular expression 
   for a valid Roman numeral.

Input Format:

 - A single line of input containing a string of Roman characters.

Output Format:

 - Output a single line containing True or False according to the instructions above.

Constraints:

The number will be between 1 and 3999 (both included).

Sample Input:

CDXXI

Sample Output:

True

'''

regex_pattern = r"^(?!$)(?:M{0,3})(?:CM|CD|D?C{0,3})(?:XC|XL|L?X{0,3})(?:IX|IV|V?I{0,3})$"

import re
print(str(bool(re.match(regex_pattern, input()))))


# normal code without using the regex.
'''
def valid_roman(roman_no: str) -> bool:
    if not roman_no:
        return False

    unique_roman = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000,
    }

    total = 0
    for i in range(len(roman_no)):
        if roman_no[i] not in unique_roman:
            return False
        curr = unique_roman[roman_no[i]]
        if i + 1 < len(roman_no) and curr < unique_roman[roman_no[i + 1]]:
            total -= curr
        else:
            total += curr

    if not (1 <= total <= 3999):
        return False

    roman_pairs = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'),  (90, 'XC'),  (50, 'L'),  (40, 'XL'),
        (10, 'X'),   (9, 'IX'),   (5, 'V'),   (4, 'IV'),
        (1, 'I'),
    ]

    rebuilt = []
    rem = total
    for val, sym in roman_pairs:
        while rem >= val:
            rebuilt.append(sym)
            rem -= val

    return "".join(rebuilt) == roman_no


roman_input = input().strip()
print(valid_roman(roman_input))

'''