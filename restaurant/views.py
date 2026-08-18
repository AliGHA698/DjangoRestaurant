from django.shortcuts import render, redirect, get_object_or_404

from .models import Chef, Food, Customer, Order, OrderComplete
from .forms import (
    ChefForm,
    FoodForm,
    CustomerForm,
    OrderForm,
    OrderCompleteForm
)


# =========================
# HOME
# =========================

def home(request):
    return render(request, 'restaurant/home.html')


# =========================
# CHEF CRUD
# =========================

def chef_list(request):
    chefs = Chef.objects.all()
    return render(request, 'restaurant/chef_list.html', {'chefs': chefs})


def chef_create(request):
    if request.method == 'POST':
        form = ChefForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('chef_list')

    else:
        form = ChefForm()

    return render(request, 'restaurant/chef_form.html', {'form': form})


def chef_update(request, id):
    chef = get_object_or_404(Chef, id=id)

    if request.method == 'POST':
        form = ChefForm(request.POST, instance=chef)

        if form.is_valid():
            form.save()
            return redirect('chef_list')

    else:
        form = ChefForm(instance=chef)

    return render(request, 'restaurant/chef_form.html', {'form': form})


def chef_delete(request, id):
    chef = get_object_or_404(Chef, id=id)

    if request.method == 'POST':
        chef.delete()
        return redirect('chef_list')

    return render(request, 'restaurant/chef_confirm_delete.html', {'chef': chef})


# =========================
# FOOD CRUD
# =========================

def food_list(request):
    foods = Food.objects.all()
    return render(request, 'restaurant/food_list.html', {'foods': foods})


def food_create(request):
    if request.method == 'POST':
        form = FoodForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('food_list')

    else:
        form = FoodForm()

    return render(request, 'restaurant/food_form.html', {'form': form})


def food_update(request, id):
    food = get_object_or_404(Food, id=id)

    if request.method == 'POST':
        form = FoodForm(request.POST, instance=food)

        if form.is_valid():
            form.save()
            return redirect('food_list')

    else:
        form = FoodForm(instance=food)

    return render(request, 'restaurant/food_form.html', {'form': form})


def food_delete(request, id):
    food = get_object_or_404(Food, id=id)

    if request.method == 'POST':
        food.delete()
        return redirect('food_list')

    return render(request, 'restaurant/food_confirm_delete.html', {'food': food})


# =========================
# CUSTOMER CRUD
# =========================

def customer_list(request):
    customers = Customer.objects.all()
    return render(
        request,
        'restaurant/customer_list.html',
        {'customers': customers}
    )


def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('customer_list')

    else:
        form = CustomerForm()

    return render(
        request,
        'restaurant/customer_form.html',
        {'form': form}
    )


def customer_update(request, id):
    customer = get_object_or_404(Customer, id=id)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect('customer_list')

    else:
        form = CustomerForm(instance=customer)

    return render(
        request,
        'restaurant/customer_form.html',
        {'form': form}
    )


def customer_delete(request, id):
    customer = get_object_or_404(Customer, id=id)

    if request.method == 'POST':
        customer.delete()
        return redirect('customer_list')

    return render(
        request,
        'restaurant/customer_confirm_delete.html',
        {'customer': customer}
    )


# =========================
# ORDER CRUD
# =========================

def order_list(request):
    orders = Order.objects.select_related('customer', 'food')
    return render(
        request,
        'restaurant/order_list.html',
        {'orders': orders}
    )


def order_create(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('order_list')

    else:
        form = OrderForm()

    return render(
        request,
        'restaurant/order_form.html',
        {'form': form}
    )


def order_update(request, id):
    order = get_object_or_404(Order, id=id)

    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)

        if form.is_valid():
            form.save()
            return redirect('order_list')

    else:
        form = OrderForm(instance=order)

    return render(
        request,
        'restaurant/order_form.html',
        {'form': form}
    )


def order_delete(request, id):
    order = get_object_or_404(Order, id=id)

    if request.method == 'POST':
        order.delete()
        return redirect('order_list')

    return render(
        request,
        'restaurant/order_confirm_delete.html',
        {'order': order}
    )


# =========================
# ORDER COMPLETE CRUD
# =========================

def order_complete_list(request):
    completions = OrderComplete.objects.select_related(
        'chef',
        'order'
    )

    return render(
        request,
        'restaurant/order_complete_list.html',
        {'completions': completions}
    )


def order_complete_create(request):
    if request.method == 'POST':
        form = OrderCompleteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('order_complete_list')

    else:
        form = OrderCompleteForm()

    return render(
        request,
        'restaurant/order_complete_form.html',
        {'form': form}
    )


def order_complete_update(request, id):
    completion = get_object_or_404(OrderComplete, id=id)

    if request.method == 'POST':
        form = OrderCompleteForm(
            request.POST,
            instance=completion
        )

        if form.is_valid():
            form.save()
            return redirect('order_complete_list')

    else:
        form = OrderCompleteForm(instance=completion)

    return render(
        request,
        'restaurant/order_complete_form.html',
        {'form': form}
    )


def order_complete_delete(request, id):
    completion = get_object_or_404(OrderComplete, id=id)

    if request.method == 'POST':
        completion.delete()
        return redirect('order_complete_list')

    return render(
        request,
        'restaurant/order_complete_confirm_delete.html',
        {'completion': completion}
    )