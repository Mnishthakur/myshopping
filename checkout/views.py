from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from cart.models import Cart
from .models import Order, OrderItem
import stripe


stripe.api_key = settings.STRIPE_SECRET_KEY


@login_required
def checkout_view(request):
    cart = Cart.objects.filter(user=request.user).first()
    if not cart or not cart.items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('shop:product_list')

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        city = request.POST.get('city')
        postal_code = request.POST.get('postal_code')
        phone = request.POST.get('phone')

        # Create order
        order = Order.objects.create(
            user=request.user,
            full_name=full_name,
            email=email,
            address=address,
            city=city,
            postal_code=postal_code,
            phone=phone,
            total_amount=cart.total_price,
        )

        # Create order items
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.price,
                quantity=item.quantity,
            )
            # Decrease stock
            product = item.product
            product.stock -= item.quantity
            product.save()

        # Attempt Stripe PaymentIntent (graceful fallback)
        client_secret = None
        try:
            intent = stripe.PaymentIntent.create(
                amount=int(cart.total_price * 100),
                currency='usd',
                metadata={'order_id': order.id},
            )
            order.stripe_payment_intent = intent.id
            order.save()
            client_secret = intent.client_secret
        except Exception:
            # Stripe not configured or test keys invalid - mark as paid for demo
            order.status = 'paid'
            order.save()
            cart.items.all().delete()
            messages.success(request, 'Order placed successfully! (Demo mode - payment skipped)')
            return redirect('checkout:order_success', order_id=order.id)

        # Clear the cart
        cart.items.all().delete()

        return render(request, 'checkout/payment.html', {
            'order': order,
            'client_secret': client_secret,
            'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY,
        })

    return render(request, 'checkout/checkout.html', {
        'cart': cart,
    })


@login_required
def order_success(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    return render(request, 'checkout/success.html', {'order': order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'checkout/history.html', {'orders': orders})
