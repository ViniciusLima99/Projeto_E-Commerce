def formata_valor(val):
    return 'R$ ' + f'{val:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
