from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages

from .models import Servicos, Funcionario, Features


from .forms import ContatoForms


class IndexView(FormView):
    template_name = 'index.html'
    form_class = ContatoForms #so pra dizer qual form ele ta utilizando
    sucess_url = reverse_lazy('index') #se tudo der certo ele redireciona para a url chamada 'index'

    def get_context_data(self, **kwargs):
        context = super(IndexView, self).get_context_data(**kwargs)
        context['servicos'] = Servicos.objects.order_by('?').all()
        context['funcionarios'] = Funcionario.objects.all()
        context['featuresleft'] = Features.objects.all()[0:3]
        context['featuresright'] = Features.objects.all()[3:]
        return context

    def form_valid(self, form, *args, **kwargs):
        form.EnviarEmail()
        messages.success(self.request,'Mensagem enviada com sucesso!')
        return super(IndexView, self).form_valid(form, *args, **kwargs)

    def form_invalid(self, form, *args, **kwargs):
        messages.error(self.request, 'Erro ao enviar a mensagem!')
        return super(IndexView, self).form_invalid(form, *args, **kwargs)