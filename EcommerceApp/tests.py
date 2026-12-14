from django.test import TestCase
from django.urls import reverse

from utils import cart_totals, formata_valor, valida_cpf

from .models import Produto, Variacao


class UtilsTests(TestCase):
    def test_total_usa_preco_promocional_quando_existe(self):
        carrinho = {
            '1': {'preco_quantitativo': 200.0, 'preco_quantitativo_promocional': 150.0},
            '2': {'preco_quantitativo': 50.0, 'preco_quantitativo_promocional': 0},
        }
        self.assertEqual(cart_totals(carrinho), 200.0)

    def test_formata_valor_em_reais(self):
        self.assertEqual(formata_valor(1234.5), 'R$ 1.234,50')

    def test_valida_cpf(self):
        self.assertTrue(valida_cpf('529.982.247-25'))
        self.assertFalse(valida_cpf('529.982.247-24'))
        self.assertFalse(valida_cpf('111.111.111-11'))
        self.assertFalse(valida_cpf('123'))
        self.assertFalse(valida_cpf(''))


class CarrinhoTests(TestCase):
    def setUp(self):
        self.produto = Produto.objects.create(
            nome='Camiseta', descricao_curta='Algodão', descricao_longa='Camiseta 100% algodão',
            preco_marketing=80, preco_marketing_promocional=60,
        )
        self.variacao = Variacao.objects.create(
            produto=self.produto, nome='M', preco=80, preco_promocional=60, estoque=2,
        )

    def adicionar(self, variacao):
        return self.client.get(reverse('produto:adicionaraocarrinho'), {'vid': str(variacao.id)})

    def test_adiciona_e_soma_com_preco_promocional(self):
        self.adicionar(self.variacao)
        self.adicionar(self.variacao)

        item = self.client.session['carrinho'][str(self.variacao.id)]
        self.assertEqual(item['quantidade'], 2)
        self.assertEqual(item['preco_quantitativo_promocional'], 120)
        self.assertEqual(cart_totals(self.client.session['carrinho']), 120)

    def test_nao_passa_do_estoque(self):
        for _ in range(4):
            self.adicionar(self.variacao)
        item = self.client.session['carrinho'][str(self.variacao.id)]
        self.assertEqual(item['quantidade'], 2)

    def test_sem_estoque_nao_entra_no_carrinho(self):
        esgotada = Variacao.objects.create(produto=self.produto, nome='G', preco=80, estoque=0)
        self.adicionar(esgotada)
        self.assertNotIn(str(esgotada.id), self.client.session.get('carrinho', {}))

    def test_remover_do_carrinho(self):
        self.adicionar(self.variacao)
        self.client.get(reverse('produto:removerdocarrinho'), {'vid': str(self.variacao.id)})
        self.assertEqual(self.client.session['carrinho'], {})

    def test_busca_sem_termo_nao_quebra(self):
        resposta = self.client.get(reverse('produto:busca'))
        self.assertEqual(resposta.status_code, 200)

    def test_busca_encontra_produto(self):
        resposta = self.client.get(reverse('produto:busca'), {'termo': 'algodão'})
        self.assertContains(resposta, 'Camiseta')

    def test_finalizar_exige_login(self):
        resposta = self.client.get(reverse('produto:finalizar'))
        self.assertRedirects(resposta, reverse('perfil:criar'), fetch_redirect_response=False)
