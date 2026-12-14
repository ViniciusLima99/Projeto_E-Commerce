def cart_totals(carrinho):
    return sum(
        item.get('preco_quantitativo_promocional') or item.get('preco_quantitativo') or 0
        for item in carrinho.values()
    )
