def char_count(s):
    dict={}
    for char in s:
     dict[char] = dict.get(char, 0) + 1

    return dict

name = input("Enter a string: ")
print(f"Character occurrences in '{name}': {char_count(name)}")

def char_freq(s):
    char_count = {}
    for char in s:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

name = input("Enter a string: ")
print(f"Character frequencies in '{name}': {char_freq(name)}")


def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]


name = input("Enter a string: ")
print(f"Is '{name}' a palindrome? {is_palindrome(name)}")
print(f"Is '{name}' a palindrome? {name.lower().replace(' ', '') == ''.join(reversed(name.lower().replace(' ', '')))}")

name = input("Enter a string: ")
print(name[0:-1])
print(name[1:]) 
print(name[::-1])
print(name[::2])
print(name[1::2])
print(name[::])


print(''.join(reversed(name[::-1])))

name="Chandra"
rev_name = ""
for char in name:
    rev_name = char + rev_name
print(rev_name)


name = "Chandra"
chars = list(name)
left, right = 0, len(chars) - 1

while left < right:
    chars[left], chars[right] = chars[right], chars[left]
    left += 1
    right -= 1

rev_name = "".join(chars)  # 'ardnahC'


name = "Chandra"
rev_chars = []

for i in range(len(name) - 1, -1, -1):
    rev_chars.append(name[i])

rev_name = "".join(rev_chars)  # 'ardnahC'


name = "Chandra"
stack = list(name)
rev_chars = []

while stack:
    rev_chars.append(stack.pop())

rev_name = "".join(rev_chars)  # 'ardnahC'


def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

rev_name = reverse_string("Chandra")  # 'ardnahC'
