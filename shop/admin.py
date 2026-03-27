from django.contrib import admin
from .models import Category, Product, Order, OrderProduct, ShippingAddress


admin.site.register([Category, Product, Order, OrderProduct, ShippingAddress])
