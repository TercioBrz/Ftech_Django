from rest_framework import serializers
from .models import *
from .services import SaleService


class BaseSerializer(serializers.ModelSerializer):
    class Meta:
        abstract = True
        fields = '__all__'

class ZoneSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Zone

    def to_internal_value(self, data): # JSON -> DICT/python

        data = super().to_internal_value(data)
        data['name'] = data['name'].capitalize()

        return data


class CitySerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = City

    def to_internal_value(self, data):
        data = super().to_internal_value(data)
        data['name'] = data['name'].capitalize()
        return data


class MaritalStatusSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = MaritalStatus


class CustomerSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Customer

    def validate_gender(self, value):
        if value not in ['M', 'F']:
            raise serializers.ValidationError('Gender must be M or F')
        return value

    def validate_district(self,value):

        if not value:
            raise serializers.ValidationError('District must be specified')
        return value


class EmployeeSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Employee

    def to_representation(self, instance):

        rep = super().to_representation(instance)
        rep['salary'] = f"{rep['salary']:.2f}"

        return rep

class BranchSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Branch


class DepartmentSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Department


class SaleSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Sale


class ProductSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Product

    def validate(self,attrs):

        if attrs['cost_price'] > attrs['sale_price']:
            raise serializers.ValidationError({
            'sale_price': 'Sale must be greater than Cost Price'
        })

        return attrs


class ProductGroupSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = ProductGroup


class SupplierSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = Supplier


class SaleItemSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = SaleItem


class StateSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = State


class DistrictSerializer(BaseSerializer):
    class Meta(BaseSerializer.Meta):
        model = District
