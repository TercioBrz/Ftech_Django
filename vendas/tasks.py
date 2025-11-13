from celery import shared_task
from .models import *

@shared_task(bind=True)
def novos_departmentos(self,name_departament):
    return f"nome do novo Departamento {name_departament}: ID {self.request.id}"

