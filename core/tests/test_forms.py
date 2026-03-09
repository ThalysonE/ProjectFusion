from django.test import TestCase
from  core.forms import ContatoForms


class ContatoFormsTestCase(TestCase):

    def setUp(self):
        self.nome = 'Thalyson Santos'
        self.email = 'thalysonelione80@gmail.com'
        self.assunto = 'Assunto qualquer'
        self.mensagem = 'Mensagem qualquer'

        self.dados = {
            'nome':self.nome,
            'email': self.email,
            'assunto': self.assunto,
            'mensagem': self.mensagem
        }
        self.form = ContatoForms(self.dados) # equivalente ao ContatoForms(request.POST) os dados chegam assim


    def test_send_email(self):
        form1 = ContatoForms(self.dados)
        form1.is_valid()
        result1 = form1.EnviarEmail()

        form2 = ContatoForms(self.dados)
        form2.is_valid()
        result2 = form2.EnviarEmail()

        self.assertEquals(result1, result2)