import django_filters
from django_filters import CharFilter, NumberFilter
from .models import *

class EmployeeFilter(django_filters.FilterSet):

    name = CharFilter(field_name='name', lookup_expr='icontains')
    salary_min = NumberFilter(field_name='salary', lookup_expr='gte')
    salary_max = NumberFilter(field_name='salary', lookup_expr='lte')

    class Meta:
        model = Employee
        fields = ['name','gender']


class CityFilter(django_filters.FilterSet):

    name = CharFilter(field_name='name', lookup_expr='icontains')

    class Meta:
        model = City
        fields = '__all__'

class ProductFilter(django_filters.FilterSet):

    name = CharFilter(field_name='name', lookup_expr='icontains')

    class Meta:
        model = Product
        fields = '__all__'



