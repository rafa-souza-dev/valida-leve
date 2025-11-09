# S.O.L.I.D
# POO

def remove_mask(cpf: str):
    return cpf.replace('.', '').replace('-', '')

def has_valid_format(cpf: str):
    cpf_without_mask = remove_mask(cpf)
    cpf_length = len(cpf_without_mask)

    if cpf_length == 11:
        return cpf_without_mask.isnumeric()

    return False

def has_valid_first_checker_digit(cpf: str):
    cpf_without_mask = remove_mask(cpf)
    first_nine_digits = cpf_without_mask[:9]
    checker_digits = cpf_without_mask[9:]
    counter = 10
    digits_sum = 0
    digits_array = list(first_nine_digits)
    for item in digits_array:
        digits_sum += int(item) * counter
        counter -= 1
    module = digits_sum % 11
    first_checker_digit = 11 - module

    if first_checker_digit < 10:
        if str(first_checker_digit) != checker_digits[0]:
            return False
    else:
        return checker_digits[0] == '0'

def has_valid_second_checker_digit(cpf: str):
    cpf_without_mask = remove_mask(cpf)
    first_ten_digits = cpf_without_mask[:10]
    last_digit = cpf_without_mask[-1]
    counter = 11
    digits_sum = 0
    digits_array = list(first_ten_digits)
    for item in digits_array:
        digits_sum += int(item) * counter
        counter -= 1
    module = digits_sum % 11
    first_checker_digit = 11 - module

    if first_checker_digit < 10:
        if str(first_checker_digit) != last_digit:
            return False
    else:
        return last_digit == '0'

def validate_cpf(cpf: str):
    validators = [has_valid_format, has_valid_first_checker_digit, has_valid_second_checker_digit]

    for validator in validators:
        if validator(cpf) == False:
            raise Exception('O CPF informado não é válido.')

    return True
