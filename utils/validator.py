def _digito(cpf, peso_inicial):
    soma = sum(int(digito) * peso for digito, peso in zip(cpf, range(peso_inicial, 1, -1)))
    resto = soma % 11
    return 0 if resto < 2 else 11 - resto


def valida_cpf(cpf):
    cpf = ''.join(filter(str.isdigit, cpf or ''))

    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    return _digito(cpf[:9], 10) == int(cpf[9]) and _digito(cpf[:10], 11) == int(cpf[10])
