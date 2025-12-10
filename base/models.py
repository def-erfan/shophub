from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.hashers import make_password

# Create your models here.
class OrderStatus(models.Model):
    status = models.CharField(max_length=32, unique=True)
    
    def __str__(self):
        return self.status


class OrderItem(models.Model):
    product = models.ForeignKey('Product', on_delete=models.CASCADE, null=True)
    quantity = models.PositiveIntegerField(default=1)
    
    @property
    def total(self):
        if self.product:
            return self.product.price * self.quantity
    
    def __str__(self):
        return f'{self.product}×{self.quantity}'


class Order(models.Model):
    order_id = models.CharField(max_length=64)
    date = models.DateField(auto_now_add=True)
    order_items = models.ManyToManyField(OrderItem)
    order_status = models.ForeignKey(OrderStatus, on_delete=models.SET_NULL, null=True)
    
    @property
    def total(self):
        price = 0
        for item in self.order_items.all():
            price += item.total
        
        return price
    
    @property
    def string(self):
        s = ''
        for item in self.order_items.all():
            s += str(item.total) + ', '
        
        return s
    
    def __str__(self):
        return self.string[:-2]
    
    
class AccountType(models.Model):
    type = models.CharField(max_length=64, unique=True)
    
    def __str__(self):
        return self.type


class Person(AbstractUser):
    first_name = models.CharField(max_length=32, null=True, blank=True)
    last_name = models.CharField(max_length=32, null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    account_type = models.ForeignKey(AccountType, on_delete=models.SET_NULL, null=True)
    address = models.TextField(max_length=1024, null=True, blank=True)
    

class User(Person):
    orders = models.ManyToManyField(Order)


class ProductCategory(models.Model):
    name = models.CharField(max_length=32, unique=True)
    
    def __str__(self):
        return self.name


class KeyFeatures(models.Model):
    feature_name = models.CharField(max_length=64, unique=True)
    
    def __str__(self):
        return self.feature_name


class Product(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=128)
    price = models.FloatField()
    # rate
    long_description = models.TextField(max_length=1024, null=True, blank=True)
    short_description = models.TextField(max_length=256, null=True, blank=True)
    features = models.ManyToManyField(KeyFeatures, related_name='Product')
    # dates
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if self.password and not self.password.startswith('pbkdf2_sha256$'):
            self.password = make_password(self.password)
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title