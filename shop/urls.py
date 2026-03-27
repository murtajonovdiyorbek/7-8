from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('category/<int:id>/', category_detail, name='category'),
    path('product/<int:id>/', product_detail, name='product'),
]