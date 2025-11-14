from django.contrib import admin
from django.apps import apps
from .models import Customer,Product

# Register your models here.
# app = apps.get_app_config('vendas') #models
#
# admin.site.register(list(app.models.values())) # Deve receber sempre a class

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name',) # colunas visiveis no admin
    search_fields = ('name',) # para pesquisa qualquer coisa

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_filter = ('name',) # list elementos unicos
    ordering = ('name',)
    list_display_links = ('name',) #campos editaveis
    list_display = ('name','commission_max')
