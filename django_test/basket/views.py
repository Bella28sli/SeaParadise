from django.shortcuts import render
from django.contrib import messages

from .basket import Basket
from .forms import BasketAddProductForm, OrderForm
from firstapp.models import Order, OrderDetails, Product

from django.utils import timezone
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from django.urls import reverse

# Create your views here.
def basket_detail(request):
    """
    Страница корзины
    """
    basket = Basket(request)
    return render(request, 'basket/detail.html', {'basket': basket})



@require_POST
def basket_add(request, product_id):
    """
    Добавить товар в корзину
    """
    basket = Basket(request)
    product = get_object_or_404(Product, id=product_id)

    form = BasketAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        basket.add(product=product, count=cd['count'], reload=cd['reload'])
        messages.success(request, f"Товар {product.title} добавлен в корзину!")

    return redirect('basket_detail')

def basket_remove(request, product_id):
    """
    Удалить товар из корзины
    """
    basket = Basket(request)
    product = get_object_or_404(Product, id=product_id)
    basket.remove(product)
    messages.warning(request, f"Товар {product.title} удалён из корзины.")
    return redirect('basket_detail')


def basket_clear(request):
    """
    Очистить корзину
    """
    basket = Basket(request)
    basket.clear()
    messages.info(request, "Корзина очищена.")
    return redirect('basket_detail')

@login_required
def basket_buy(request):
    basket = Basket(request)
    if len(basket) == 0:
        messages.error(request, "Ваша корзина пуста!")
        return redirect('basket_detail')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user,
                delivery_address=form.cleaned_data['delivery_address'],
                total=basket.get_total_price(),
                status="processing",  
            )

            for item in basket:
                OrderDetails.objects.create(
                    order=order,
                    product=item['product'],
                    amount=item['count']
                )

            basket.clear()
            messages.success(request, f"Заказ №{order.id} успешно создан!")
            return redirect('order_user_list')  
        else:
            print(form.errors)
    else:
        form = OrderForm()  

    return render(request, 'basket/detail.html', {
        'basket': basket,
        'form': form
    })

@login_required
def open_order(request, order_id):
    """
    Просмотр заказа пользователя
    """
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/detail.html', {'order': order})




