from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name



class Product(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="products")

    def __str__(self):
        return self.name



class Order(models.Model):
    PAYMENT_TYPE = {
        'cash': 'Cash',
        'card': 'Card'
    }

    created = models.DateTimeField(auto_now_add=True)
    time_delivery = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    delivery = models.BooleanField(default=False)


class OrderProduct(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.product.name


class ShippingAddress(models.Model):
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.address