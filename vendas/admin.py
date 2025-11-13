from django.contrib import admin
from django.apps import apps

# Register your models here.
app = apps.get_app_config('vendas') #models

admin.site.register(list(app.models.values())) # Deve receber sempre a class