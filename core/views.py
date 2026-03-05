from django.views.generic import TemplateView
from .models import Servicos, Funcionario, Features
class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super(IndexView, self).get_context_data(**kwargs)
        context['servicos'] = Servicos.objects.order_by('?').all()
        context['funcionarios'] = Funcionario.objects.all()
        context['featuresleft'] = Features.objects.all()[0:3]
        context['featuresright'] = Features.objects.all()[3:]
        return context

