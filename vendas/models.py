from django.db import models
from vendas.managers import *

class BaseModel(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.name if hasattr(self, "name") else "None"

class Gender(models.TextChoices):

    MALE = ('M', 'Male')
    FEMALE = ('F', 'Female')

class Zone(BaseModel):
    name = models.CharField(max_length=120)
    
    class Meta:
        db_table = 'zone'
        managed = True

    def __str__(self):
        return self.name


class State(BaseModel):
    name = models.CharField(max_length=120)
    abbreviation = models.CharField(max_length=5)

    objects = StateManager()

    class Meta:
        db_table = 'state'
        managed = True


class City(BaseModel):
    name = models.CharField(max_length=120)
    state = models.ForeignKey(State,on_delete=models.SET_NULL,null=True,db_column='id_state')

    class Meta:
        db_table = 'city'
        managed = True

class District(BaseModel):

    name = models.CharField(max_length=120)
    city = models.ForeignKey(City, on_delete=models.CASCADE, db_column='id_city')
    zone = models.ForeignKey(Zone, on_delete=models.CASCADE, db_column='id_zone')

    class Meta:
        db_table = 'district'
        managed = True


class Branch(BaseModel):
    name = models.CharField(max_length=120)
    district = models.ForeignKey(District, on_delete=models.CASCADE,db_column='id_district')

    objects = BranchManager()

    class Meta:
        db_table = 'branch'
        managed = True


class MaritalStatus(BaseModel):
    name = models.CharField(max_length=120)

    class Meta:
        db_table = 'marital_status'
        managed = True
        verbose_name_plural = "Marital Status"


class Customer(BaseModel):
    name = models.CharField(max_length=120)
    income = models.DecimalField(decimal_places=2, max_digits=16) #rends
    gender = models.CharField(max_length=1, choices=Gender.choices, default=Gender.MALE)
    district = models.ForeignKey(District, on_delete=models.CASCADE,db_column='id_district')
    marital_status = models.ForeignKey(MaritalStatus, on_delete=models.SET_NULL, null=True,db_column='id_marital_status')

    objects = CustomerManager()

    class Meta:
        db_table = 'customer'
        managed = True


class Department(BaseModel):
    name = models.CharField(max_length=120)

    class Meta:
        db_table = 'department'
        managed = True
        ordering = ['id']

class Employee(BaseModel):

    name = models.CharField(max_length=120)
    salary = models.DecimalField(decimal_places=2, max_digits=16)
    admission_date = models.DateField(auto_now_add=True)
    birth_date = models.DateField()
    gender = models.CharField(max_length=1, choices=Gender.choices, default=Gender.MALE)
    department = models.ForeignKey(Department,on_delete=models.SET_NULL,null=True,db_column='id_department')
    district = models.ForeignKey(District, on_delete=models.CASCADE,db_column='id_district')
    marital_status = models.ForeignKey(MaritalStatus, on_delete=models.SET_NULL, null=True,db_column='id_marital_status')

    objects = EmployeeManager()

    class Meta:
        db_table = 'employee'
        managed = True


class Sale(BaseModel):
    date = models.DateTimeField(auto_now_add=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE,db_column='id_customer')
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,db_column='id_branch') #filial
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE,db_column='id_employee')

    objects = SalesManager()

    class Meta:
        db_table = 'sale'
        managed = True

    def __str__(self):
        return f'Sale as {self.date}'[:27] + f' from {self.employee.name} for {self.customer.name}'

class Supplier(BaseModel):
    name = models.CharField(max_length=120)
    legal_document = models.CharField(max_length=120)

    class Meta:
        db_table = 'supplier'
        managed = True

class ProductGroup(BaseModel):
    name = models.CharField(max_length=120)
    commission_percentage = models.DecimalField(decimal_places=2, max_digits=5)
    gain_percentage = models.DecimalField(decimal_places=2, max_digits=5)

    class Meta:
        db_table = 'product_group'
        managed = True

class Product(BaseModel):
    name = models.CharField(max_length=120)
    cost_price = models.DecimalField(decimal_places=2, max_digits=16)
    sale_price = models.DecimalField(decimal_places=2, max_digits=16)
    commission_max = models.DecimalField(decimal_places=2,max_digits=15,default=0.00)

    product_group = models.ForeignKey(ProductGroup, on_delete=models.CASCADE,db_column='id_product_group')
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE,db_column='id_supplier')

    objects = ProductManager()

    class Meta:
        db_table = 'product'
        managed = True


class SaleItem(BaseModel):
    quantity = models.PositiveIntegerField()
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE,db_column='id_sale',related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE,db_column='id_product',related_name="product")

    class Meta:
        db_table = 'sale_item'
        managed = True

    def __str__(self):
        return  f'{self.sale.id}: {self.product} -> Quantity: {self.quantity}'