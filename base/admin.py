from django.contrib import admin
from .models import OrderStatus, OrderItem, Order, AccountType, Person, User, ProductCategory, KeyFeatures, Product

# Register your models here.
admin.site.register(OrderStatus)
admin.site.register(OrderItem)
admin.site.register(Order)
admin.site.register(AccountType)
admin.site.register(Person)
admin.site.register(User)
admin.site.register(ProductCategory)
admin.site.register(KeyFeatures)
admin.site.register(Product)