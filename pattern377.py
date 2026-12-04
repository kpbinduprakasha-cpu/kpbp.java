variable_name = input()

first_character = variable_name[0]
unicode_value = ord(first_character)

is_upper = (unicode_value >= 65) and (unicode_value <= 90)
is_lower = (unicode_value >= 97) and (unicode_value <= 122)
is_underscore = (first_character == "_")

is_valid = is_upper or is_lower or is_underscore

print(is_valid)