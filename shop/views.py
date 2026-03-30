from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from sqlalchemy.testing import eq_clause_element

from .models import Category, Product, Order, OrderProduct, ShippingAddress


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

@login_required(login_url='login')
def add_to_cart(request, product_id, current_value):
    if request.headers.get('x-requested-with') != 'XMLHttpRequest':
        return JsonResponse({'error': 'Invalid request'}, status=400)

    product = get_object_or_404(Product, id=product_id)

    order, created = Order.objects.get_or_create(user=request.user, is_completed=False)
    order_product, created = OrderProduct.objects.get_or_create(order=order, product=product)

    order_product.quantity = current_value
    order_product.price = product.price
    order_product.save()


    return JsonResponse({
        "succes": True,
        "cart_count": current_value,
    })

