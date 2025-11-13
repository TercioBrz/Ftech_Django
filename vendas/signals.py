
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from .tasks import *

from vendas.models import *

@receiver(pre_save, sender=SaleItem)
def calculate_commission_product(sender,instance,*args,**kwargs):

    commission = (instance.product.sale_price * (instance.product.product_group.commission_percentage / 100)) * instance.quantity
    instance.product.commission_max = commission

    with open('relatorio_comissão.txt', 'a+') as file:
        file.write(f"{instance.product.commission_max:.2f}")

