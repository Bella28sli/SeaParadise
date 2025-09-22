from django.contrib import admin
# Register your models here.
from .models import Order, OrderDetails, Product, Animal, Family, FishTank, Decor, EquipmentType, Equipment, AnimalCompatibility


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    pass

@admin.register(OrderDetails)
class OrderDetailsAdmin(admin.ModelAdmin):
    pass

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    pass

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    pass

@admin.register(Family)
class FamilyAdmin(admin.ModelAdmin):
    pass

@admin.register(FishTank)
class FishTankAdmin(admin.ModelAdmin):
    pass

@admin.register(Decor)
class DecorAdmin(admin.ModelAdmin):
    pass

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    pass

@admin.register(EquipmentType)
class EquipmentTypeAdmin(admin.ModelAdmin):
    pass

@admin.register(AnimalCompatibility)
class AnimalCompatibilityAdmin(admin.ModelAdmin):
    pass
