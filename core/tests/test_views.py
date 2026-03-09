from django.test import TestCase
from django.test import Client
from django.urls import reverse_lazy


class IndexViewTestCase(TestCase):
    def setUp(self):
        self.dados = {
            'nome': 'Thalyson Santos',
            'email': 'thalysonelione80@gmail.com',
            'assunto': 'Assunto qualquer',
            'mensagem': 'Mensagem qualquer',
        }

        self.cliente = Client()

    def test_form_valid(self):
        request = self.cliente.post(reverse_lazy('index'), data=self.dados)
        self.assertEquals(request.status_code, 302)  # status de redirecionado

    def test_form_invalid(self):
        dados = {
            'nome': 'Thalyson Santos',
            'email': 'thalysonelione80@gmail.com',
            'assunto': 'Assunto qualquer',
        }
        request = self.cliente.post(reverse_lazy('index'), data=dados)
        self.assertEquals(request.status_code, 200)  # status de erro
