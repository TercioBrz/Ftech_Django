from django.db import models
from django.db.models import Q, F, ExpressionWrapper, DecimalField, Count,Sum

class BranchQuerySet(models.QuerySet):
    def total_sale_by_branch_2011(self):
        return self.filter(sale__date__year=2011).annotate(total_sales=Count('sale')).values('name','total_sales')

class BranchManager(models.Manager):
    def get_queryset(self):
        return BranchQuerySet(self.model, using=self._db)

    def total_sale_by_branch_2011(self):
        return self.get_queryset().total_sale_by_branch_2011()

class StateQuerySet(models.QuerySet):
    def total_city_by_state(self):
        return  self.annotate(total_city=Count('city')).values_list('name','total_city')

class StateManager(models.Manager):
    def get_queryset(self):
        return StateQuerySet(self.model, using=self._db)

    def total_city_by_state(self):
        return self.get_queryset().total_city_by_state()

class ProductQuerySet(models.QuerySet):
    def count_by_products_groups(self):
        return self.values('product_group__name').annotate(total=Count('id'))

class ProductManager(models.Manager):
    def get_queryset(self):
        return ProductQuerySet(self.model, using=self._db)

    def count_by_products_groups(self):
        return self.get_queryset().count_by_products_groups()

class SalesQuerySet(models.QuerySet):

    def total_sale_by_zone_2011(self):

        return self.filter(date__year=2011).annotate(
                total_sales_zone=ExpressionWrapper(
                    F('saleitem__product__sale_price') * F('saleitem__quantity'),output_field=DecimalField(decimal_places=2))
                ).annotate(zone_name=F('customer__district__zone__name')
                ).values('zone_name').annotate(
                total=Sum('total_sales_zone'))

class SalesManager(models.Manager):

    def get_queryset(self):
        return SalesQuerySet(self.model, using=self._db)

    def total_sale_by_zone_2011(self):
        return self.get_queryset().total_sale_by_zone_2011()



class EmployeeQuerySet(models.QuerySet):
    def between_5000_and_10000(self):
        return self.filter(
            salary__range=(5000,10000)
        )

    def count_by_marital_status(self):
        return self.values('marital_status__name').annotate(total=Count('id'))

class EmployeeManager(models.Manager):
    def get_queryset(self):
        return EmployeeQuerySet(self.model, using=self._db)

    def between_5000_and_10000(self):
        return self.get_queryset().between_5000_and_10000()

    def count_by_marital_status(self):
        return self.get_queryset().count_by_marital_status()


class CustomerQuerySet(models.QuerySet):
    def monthly_income_bonus(self):
        return self.annotate(
            bonus=ExpressionWrapper(
                F('income') * 1.25,
                output_field=DecimalField(max_digits=16, decimal_places=2)
            )
        )

class CustomerManager(models.Manager):
    def get_queryset(self):
        return CustomerQuerySet(self.model, using=self._db)

    def monthly_income_bonus(self):
        return self.get_queryset().monthly_income_bonus()