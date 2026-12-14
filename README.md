# E-commerce em Django

Loja virtual com catálogo, variações de produto com estoque e preço promocional, carrinho na sessão, cadastro de clientes com validação de CPF e pedidos.

![Lista de produtos](docs/loja.png)

**Stack:** Python · Django 5 · SQLite ou PostgreSQL · Bootstrap · crispy-forms · GitHub Actions

## Funcionalidades

- Catálogo paginado, página de detalhe e busca por nome e descrição
- Variações por produto (tamanho, cor), cada uma com preço, preço promocional e estoque
- Carrinho guardado na sessão: respeita o estoque, soma pelo preço promocional quando existe
- Cadastro de cliente com perfil, endereço e CPF validado pelos dígitos verificadores
- Finalização e listagem de pedidos para o usuário logado
- Painel de administração do Django para cadastrar produtos

## Rodando

```bash
python -m venv .venv
source .venv/bin/activate      # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Cadastre produtos em http://localhost:8000/admin e veja a loja em http://localhost:8000.

Sem configuração, o projeto usa SQLite. Para PostgreSQL e produção, use variáveis de ambiente:

| Variável | Uso |
|---|---|
| `DJANGO_SECRET_KEY` | Chave secreta (obrigatória em produção) |
| `DJANGO_DEBUG` | `1` para desenvolvimento, `0` para produção |
| `DJANGO_ALLOWED_HOSTS` | Hosts permitidos, separados por vírgula |
| `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT` | Conexão com o PostgreSQL; se `POSTGRES_DB` estiver definida, ele é usado no lugar do SQLite |

## Testes

```bash
python manage.py test
```

Cobrem o total do carrinho com preço promocional, limite de estoque, produto esgotado, remoção do carrinho, busca, acesso à finalização sem login, formatação de valores e validação de CPF.

## Estrutura

```
EcommerceApp/   produtos, variações, carrinho e busca
perfil/         cadastro, login e perfil do cliente
pedido/         criação e listagem de pedidos
utils/          cálculo do carrinho, formatação de preço e validação de CPF
base_templates/ layout e componentes compartilhados
```
