import cpf_validator

def test_remove_mask_function():
    cpf = '145.382.206-20'
    cpf_without_mask = '14538220620'

    assert cpf_validator.remove_mask(cpf) == cpf_without_mask

def test_has_valid_format_with_invalid_format_function():
    cpf = '145.382.206-2'

    assert cpf_validator.has_valid_format(cpf) == False

def test_has_valid_format_with_valid_format_function():
    cpf = '145.382.206-20'

    assert cpf_validator.has_valid_format(cpf) == True

def test_has_valid_format_with_invalid_unmasked_format_function():
    cpf = '1453822062'

    assert cpf_validator.has_valid_format(cpf) == False

def test_has_valid_format_with_valid_unmasked_format_function():
    cpf = '14538220620'

    assert cpf_validator.has_valid_format(cpf) == True

def test_validate_cpf_with_valid_cpf():
    cpf = '879.059.590-40'

    assert cpf_validator.validate_cpf(cpf) == True
