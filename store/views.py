from django.shortcuts import render, get_object_or_404
from .models import Product, Cart

def home(request):
    return render(request, "home.html")

def products(request):
    items = Product.objects.all()
    return render(request, "products.html", {"products": items})

def product_detail(request, pk):
    item = get_object_or_404(Product, pk=pk)
    return render(request, "product_detail.html", {"product": item})

def cart(request):
    user_cart = Cart.objects.get(user=request.user)
    return render(request, "cart.html", {"cart": user_cart})
