from django.db import transaction
from django.utils import timezone
from decimal import Decimal
from vendas.models import *
from vendas.tasks import *


class SaleService:

    @staticmethod
    @transaction.atomic
    def create_sale(customer,branch,employee,items):
        pass

class ZoneService:

    @staticmethod
    def check_zone(name_zone):

        zones = Zone.objects.all().values_list("name", flat=True)

        if name_zone not in zones:
            raise Exception(f"Zone {name_zone} not found")


class DepartamentService:

    @staticmethod
    def check_zone(name_departament):
        departments = Department.objects.all().values_list("name", flat=True)

        if name_departament not in departments:
            novos_departmentos.delay(name_departament)
