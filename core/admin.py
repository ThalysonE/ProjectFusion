from django.contrib import admin

from .models import Cargo, Funcionario, Servicos, Features

@admin.register(Cargo)
class CargoAdmin(admin.ModelAdmin):
    list_display = ('cargo', 'ativo' ,'modificacao')

@admin.register(Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cargo', 'bio', 'modificacao')

@admin.register(Servicos)
class ServicosAdmin(admin.ModelAdmin):
    list_display =  ('servico', 'decricao', 'modificacao')

@admin.register(Features)
class FeaturesAdmin(admin.ModelAdmin):
    list_display = ('nome', 'descricao', 'modificacao')