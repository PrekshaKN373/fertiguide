from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.urls import reverse
from django.db import transaction
from django.views.decorators.http import require_POST
from .models import Product, Order, OrderItem


# 🏠 Home Page
def shop_home(request):
    return render(request, 'shop/home.html')


# 🧺 Category Page
def category_products(request, category):
    products = Product.objects.filter(category=category)
    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)
    return render(request, 'shop/category.html', {'products': products, 'category': category})


# 🧩 Helper for cart
def _get_cart(session):
    return session.setdefault('cart', {})


# ➕ Add to Cart
@require_POST
def add_to_cart(request):
    slug = request.POST.get('slug')
    qty = int(request.POST.get('qty', 1))
    product = get_object_or_404(Product, slug=slug)
    cart = _get_cart(request.session)
    if slug in cart:
        cart[slug]['qty'] += qty
    else:
        cart[slug] = {
            'name': product.name,
            'price': float(product.price),
            'qty': qty,
            'image': product.image.url if product.image else ''
        }
    request.session.modified = True
    return JsonResponse({'success': True})


# 🛒 Cart View
def cart_view(request):
    cart = _get_cart(request.session)
    total = sum(v['price'] * v['qty'] for v in cart.values())
    return render(request, 'shop/cart.html', {'cart': cart, 'total': total})


# ✏️ Update Cart
@require_POST
def update_cart(request):
    slug = request.POST.get('slug')
    qty = int(request.POST.get('qty', 0))
    cart = _get_cart(request.session)
    if slug in cart:
        if qty <= 0:
            del cart[slug]
        else:
            cart[slug]['qty'] = qty
    request.session.modified = True
    return JsonResponse({'success': True})


# 💳 Checkout Page
@transaction.atomic
def checkout(request):
    cart = _get_cart(request.session)
    if not cart:
        return redirect('shop:shop_home')

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        total = sum(v['price'] * v['qty'] for v in cart.values())

        order = Order.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            total_amount=total,
            paid=True,
            status='approved'
        )

        for slug, item in cart.items():
            product = Product.objects.get(slug=slug)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item['qty'],
                price=item['price']
            )

        request.session['cart'] = {}
        request.session.modified = True
        return redirect(reverse('shop:success', args=[order.id]))

    total = sum(v['price'] * v['qty'] for v in cart.values())
    return render(request, 'shop/checkout.html', {'cart': cart, 'total': total})


# ⚡ Buy Now (creates pending order)
@transaction.atomic
def buy_now(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        # create new pending order
        order = Order.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            total_amount=product.price,
            paid=False,
            status='pending'
        )

        OrderItem.objects.create(order=order, product=product, quantity=1, price=product.price)

        return redirect('shop:make_payment', order.id)

    return render(request, 'shop/payment.html', {'product': product})


# 💰 Make Payment (only visible if approved)
@transaction.atomic
def make_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # Only show payment button if order is approved
    if order.status.lower() != 'approved':
        return render(request, 'shop/request_sent.html', {'order': order, 'message': 'Waiting for admin approval'})

    if request.method == 'POST':
        # mark order as paid
        order.paid = True
        order.status = 'approved'
        order.save()
        return redirect('shop:success', order.id)

    return render(request, 'shop/payment.html', {'order': order, 'product': order.items.first().product})


# ✅ Payment Success View
def success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'shop/success.html', {'order': order})
