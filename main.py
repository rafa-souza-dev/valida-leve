from cpf_validator import validate_cpf

print("Bem-vindo, Canguru!")
print("Informe o CPF que deseja validar:")
cpf = input()

try:
    validate_cpf(cpf)
    print('É válido.')
except Exception as error:
    print('É inválido.')
finally:
    print('Obrigado, volte sempre!')
