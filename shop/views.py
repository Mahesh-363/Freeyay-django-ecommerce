
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import ProductSerializer, OrderSerializer


from .models import Product, Order, OrderItem


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('products')
        else:
            return render(request, 'shop/login.html', {
                'error': 'Invalid Username or Password'
            })

    return render(request, 'shop/login.html')



from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def success_view(request):
    return render(request, 'shop/success.html')



from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login')


from django.contrib.auth.decorators import login_required
from .models import Product

@login_required(login_url='login')
def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/products.html', {'products': products})




from django.shortcuts import get_object_or_404

@login_required(login_url='login')
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart

    return redirect('products')


@login_required(login_url='login')
def view_cart(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())

    cart_items = []
    total = 0

    for product in products:
        qty = cart[str(product.id)]
        subtotal = product.price * qty
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal
        })

    return render(request, 'shop/cart.html', {
        'cart_items': cart_items,
        'total': total
    })


@login_required(login_url='login')
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart

    return redirect('view_cart')


@login_required(login_url='login')
def update_quantity(request, product_id, action):
    cart = request.session.get('cart', {})

    pid = str(product_id)

    if pid in cart:
        if action == 'increase':
            cart[pid] += 1
        elif action == 'decrease':
            cart[pid] -= 1
            if cart[pid] <= 0:
                del cart[pid]

    request.session['cart'] = cart
    return redirect('view_cart')


@login_required(login_url='login')
def checkout(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())

    total = 0
    for p in products:
        total += p.price * cart[str(p.id)]

    if request.method == "POST":
        order = Order.objects.create(
            user=request.user,
            total_amount=total
        )

        for product in products:
            qty = cart[str(product.id)]

            if product.stock < qty:
                return HttpResponse("Stock not available")

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                price=product.price
            )

            product.stock -= qty
            product.save()

        request.session['cart'] = {}
        return redirect('order_success')

    return render(request, 'shop/checkout.html', {'total': total})


@login_required
def order_success(request):
    return render(request, 'shop/order_success.html')


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'shop/orders.html', {'orders': orders})


@api_view(['GET'])
def api_products(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_orders(request):
    orders = Order.objects.filter(user=request.user)
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)
