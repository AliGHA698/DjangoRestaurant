from django.urls import path

from . import views


urlpatterns = [

    # Home
    path('', views.home, name='home'),

    # Chef
    path('chefs/', views.chef_list, name='chef_list'),
    path('chefs/create/', views.chef_create, name='chef_create'),
    path('chefs/<int:id>/update/', views.chef_update, name='chef_update'),
    path('chefs/<int:id>/delete/', views.chef_delete, name='chef_delete'),

    # Food
    path('foods/', views.food_list, name='food_list'),
    path('foods/create/', views.food_create, name='food_create'),
    path('foods/<int:id>/update/', views.food_update, name='food_update'),
    path('foods/<int:id>/delete/', views.food_delete, name='food_delete'),

    # Customer
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/create/', views.customer_create, name='customer_create'),
    path(
        'customers/<int:id>/update/',
        views.customer_update,
        name='customer_update'
    ),
    path(
        'customers/<int:id>/delete/',
        views.customer_delete,
        name='customer_delete'
    ),

    # Order
    path('orders/', views.order_list, name='order_list'),
    path('orders/create/', views.order_create, name='order_create'),
    path(
        'orders/<int:id>/update/',
        views.order_update,
        name='order_update'
    ),
    path(
        'orders/<int:id>/delete/',
        views.order_delete,
        name='order_delete'
    ),

    # Order Complete
    path(
        'completed-orders/',
        views.order_complete_list,
        name='order_complete_list'
    ),
    path(
        'completed-orders/create/',
        views.order_complete_create,
        name='order_complete_create'
    ),
    path(
        'completed-orders/<int:id>/update/',
        views.order_complete_update,
        name='order_complete_update'
    ),
    path(
        'completed-orders/<int:id>/delete/',
        views.order_complete_delete,
        name='order_complete_delete'
    ),
]