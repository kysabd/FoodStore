from django.shortcuts import render, redirect
from .models import Product, Category
from .cart import Cart

def catalog(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'shop/catalog.html', {'products': products, 'categories': categories})

def add_to_cart(request, product_id):
    cart = Cart(request)
    cart.add(product_id)
    return redirect('catalog')

def cart_detail(request):
    cart = Cart(request)
    items = []
    total = 0
    for p_id, data in cart.cart.items():
        product = Product.objects.get(id=p_id)
        item_total = product.price * data['quantity']
        total += item_total
        items.append({'product': product, 'quantity': data['quantity'], 'total': item_total})
    
    return render(request, 'shop/cart.html', {'items': items, 'total': total})