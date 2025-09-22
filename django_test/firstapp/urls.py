from django.contrib import admin
from django.urls import include, path

from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('contacts/', contacts, name='contacts'),
    path('catalog/', catalog, name='catalog'),
    path('faq/', faq, name='faq'),
    path('about/', about, name='about'),
    path('accounts/', include('accounts.urls')),  
    path('basket/', include('basket.urls')),


    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('products/create/', ProductCreateView.as_view(), name='product_create'),
    path('products/<int:pk>/update/', ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),

    path('orders/', OrderListView.as_view(), name='order_list'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order_detail'),
    path('orders/create/', OrderCreateView.as_view(), name='order_create'),
    path('orders/<int:pk>/update/', OrderUpdateView.as_view(), name='order_update'),
    path('orders/<int:pk>/delete/', OrderDeleteView.as_view(), name='order_delete'),
    path('orders/order_user_list/', order_user_list, name='order_user_list'),

    path('orderdetails/', OrderDetailsListView.as_view(), name='orderdetails_list'),
    path('orderdetails/<int:pk>/update/', OrderDetailsUpdateView.as_view(), name='orderdetails_update'),
    path('orderdetails/create/', OrderDetailsCreateView.as_view(), name='orderdetails_create'),
    path('orderdetails/<int:pk>/delete/', OrderDetailsDeleteView.as_view(), name='orderdetails_delete'),

    path('families/', FamilyListView.as_view(), name='family_list'),
    path('families/create/', FamilyCreateView.as_view(), name='family_create'),
    path('families/<int:pk>/update/', FamilyUpdateView.as_view(), name='family_update'),
    path('families/<int:pk>/delete/', FamilyDeleteView.as_view(), name='family_delete'),

    path('animals/', AnimalListView.as_view(), name='animal_list'),
    path('animals/<int:pk>/', AnimalDetailView.as_view(), name='animal_detail'),
    path('animals/create/', AnimalCreateView.as_view(), name='animal_create'),
    path('animals/<int:pk>/update/', AnimalUpdateView.as_view(), name='animal_update'),
    path('animals/<int:pk>/delete/', AnimalDeleteView.as_view(), name='animal_delete'),

    path('animalcompatibilities/', AnimalCompatibilityListView.as_view(), name='animalcompatibility_list'),
    path('animalcompatibilities/<int:pk>/', AnimalCompatibilityDetailView.as_view(), name='animalcompatibility_detail'),
    path('animalcompatibilities/create/', AnimalCompatibilityCreateView.as_view(), name='animalcompatibility_create'),
    path('animalcompatibilities/<int:pk>/update/', AnimalCompatibilityUpdateView.as_view(), name='animalcompatibility_update'),
    path('animalcompatibilities/<int:pk>/delete/', AnimalCompatibilityDeleteView.as_view(), name='animalcompatibility_delete'),

    path('decors/', DecorListView.as_view(), name='decor_list'),
    path('decors/<int:pk>/', DecorDetailView.as_view(), name='decor_detail'),
    path('decors/create/', DecorCreateView.as_view(), name='decor_create'),
    path('decors/<int:pk>/update/', DecorUpdateView.as_view(), name='decor_update'),
    path('decors/<int:pk>/delete/', DecorDeleteView.as_view(), name='decor_delete'),

    path('equipments/', EquipmentListView.as_view(), name='equipment_list'),
    path('equipments/<int:pk>/', EquipmentDetailView.as_view(), name='equipment_detail'),
    path('equipments/create/', EquipmentCreateView.as_view(), name='equipment_create'),
    path('equipments/<int:pk>/update/', EquipmentUpdateView.as_view(), name='equipment_update'),
    path('equipments/<int:pk>/delete/', EquipmentDeleteView.as_view(), name='equipment_delete'),

    path('fishtanks/', FishTankListView.as_view(), name='fishtank_list'),
    path('fishtanks/<int:pk>/', FishTankDetailView.as_view(), name='fishtank_detail'),
    path('fishtanks/create/', FishTankCreateView.as_view(), name='fishtank_create'),
    path('fishtanks/<int:pk>/update/', FishTankUpdateView.as_view(), name='fishtank_update'),
    path('fishtanks/<int:pk>/delete/', FishTankDeleteView.as_view(), name='fishtank_delete'),


    path('equipmenttypes/', EquipmentTypeListView.as_view(), name='equipmenttype_list'),
    path('equipmenttypes/create/', EquipmentTypeCreateView.as_view(), name='equipmenttype_create'),
    path('equipmenttypes/<int:pk>/update/', EquipmentTypeUpdateView.as_view(), name='equipmenttype_update'),
    path('equipmenttypes/<int:pk>/delete/', EquipmentTypeDeleteView.as_view(), name='equipmenttype_delete'),
]

