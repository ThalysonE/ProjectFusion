from cProfile import label
from django.core.mail.message import EmailMessage

from django import forms


class ContatoForms(forms.Form):
    nome = forms.CharField(label='Nome', max_length=100)
    email = forms.EmailField(label='Email', max_length=140)
    assunto = forms.CharField(label='Assunto', max_length=100)
    mensagem = forms.CharField(label= 'Mensagem', widget = forms.Textarea())

    def EnviarEmail(self):
        nome = self.cleaned_data['nome']
        email = self.cleaned_data['email']
        assunto = self.cleaned_data['assunto']
        mensagem = self.cleaned_data['mensagem']

        conteudo = f'Nome:{nome}\n Email:{email} \nAssunto:{assunto}\nMensagem:{mensagem}'

        mail =EmailMessage(
            subject=assunto,
            body=conteudo,
            from_email='Thalysonelione80@gmail.com',
            to=['thalysonelione8@gmail.com'],
            headers={'Reply-to': email}
        )
        mail.send()



