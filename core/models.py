from django.db import models
from stdimage import StdImageField


class Base(models.Model):
    criacao = models.DateField("Criação", auto_now_add=True)
    modificacao = models.DateField("Modificação", auto_now=True)
    ativo = models.BooleanField("Ativo", default=True)

    class Meta:
        abstract = True

class Servicos(Base):
    ICONE_CHOICES = (
        ('ini-log', "Engrenagem"),
        ('ini-stats-up', "Gráfico"),
        ('ini-users', 'Usuários'),
        ('ini-layers', 'Design'),
        ('ini-mobile', 'Mobile'),
        ('ini-rocket', 'Foguete')
    )
    servico = models.CharField("Serviços", max_length=100)
    decricao = models.TextField('Descrição', max_length=200)
    icone = models.CharField('Icone', choices=ICONE_CHOICES)

    class Meta:
        verbose_name = 'Serviço'
        verbose_name_plural = 'Serviços'

    def __str__(self):
        return self.servico

class Cargo(Base):
    cargo = models.CharField("Cargo", max_length=100)

    class Meta:
        verbose_name = 'Cargo'
        verbose_name_plural = 'Cargos'

    def __str__(self):
        return self.cargo


class Funcionario(Base):
    nome = models.CharField("Nome", max_length=100)
    cargo = models.ForeignKey('core.Cargo', verbose_name='Cargo', on_delete=models.CASCADE)
    bio = models.CharField("Bio", max_length=200)
    imagem = StdImageField('Imagem', upload_to='equipe', variations={'thumb':{'width':480, 'height':480, 'crop': True}})
    facebook = models.CharField('Facebook', max_length=100, default='#')
    instagram = models.CharField('Facebook', max_length=100, default='#')
    twitter = models.CharField('Facebook', max_length=100, default='#')

    class Meta:
        verbose_name = 'Funcionário'
        verbose_name_plural='Funcionários'

    def __str__(self):
        return self.nome



class Features(Base):
    ICONE_CHOICESS = (
        ("lni-rocket", "Foguete"),
        ("lni-laptop-phone", "Telefone/Computador"),
        ("lni-cog", "HTML"),
        ("lni-leaf", "Design"),
        ("lni-layers", "Template"),
        ("lni-leaf", "Contato"),
    )
    nome = models.CharField("Nome", max_length=100)
    descricao = models.CharField("Descrição", max_length=100)
    icone = models.CharField("Icone", choices=ICONE_CHOICESS)

    class Meta:
        verbose_name = 'Features'
        verbose_name_plural = 'Features'


    def __str__(self):
        return self.nome