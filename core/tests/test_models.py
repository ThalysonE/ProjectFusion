from django.test import TestCase
from model_mommy import mommy

#Depos é so rodar o comando: coverage run manage.py test
#E depois: coverage html


class ServicoTestCase(TestCase):
    def setUp(self):
        self.servico= mommy.make('Servicos')

    def test_str(self):
        self.assertEquals(str(self.servico), str(self.servico.servico))

class FuncionarioTestCase(TestCase):
    def setUp(self):
        self.funcionario = mommy.make('Funcionario')
    def test_str(self):
        self.assertEquals(str(self.funcionario), str(self.funcionario.nome))

class CargoTestCase(TestCase):
    def setUp(self):
        self.cargo = mommy.make('Cargo')
    def test_str(self):
        self.assertEquals(str(self.cargo), str(self.cargo))


class FeaturesTestCase(TestCase):
    def setUp(self):
        self.feature = mommy.make('Features')
    def test_str(self):
        self.assertEquals(str(self.feature), str(self.feature.nome))