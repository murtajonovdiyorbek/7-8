from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def home(request):
    categories = Category.objects.all()
    products = Product.objects.all()

    context = {
        'categories': categories,
        'products': products
    }
    return render(request, 'shop/home.html', context)


def category_detail(request, id):
    categories = Category.objects.all()
    products = Product.objects.filter(category_id=id)

    context = {
        'categories': categories,
        'products': products
    }
    return render(request, 'shop/category_detail.html', context)


def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    return render(request, 'shop/product_detail.html', {'product': product})