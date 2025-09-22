from django import forms
from .models import Product, FishTank, Animal, Decor, Equipment, Order, OrderDetails, Family, EquipmentType, AnimalCompatibility


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['title', 'description', 'price', 'stock_amount', 'type', 'photo']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Описание', 'rows': 3}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': 0.01}),
            'stock_amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'type': forms.Select(attrs={'class': 'form-select'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class FishTankForm(forms.ModelForm):
    class Meta:
        model = FishTank
        fields = ['product', 'volume', 'shape', 'material']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'volume': forms.NumberInput(attrs={'class': 'form-control'}),
            'shape': forms.Select(attrs={'class': 'form-select'}),
            'material': forms.Select(attrs={'class': 'form-select'}),
        }

class AnimalForm(forms.ModelForm):
    class Meta:
        model = Animal
        fields = ['product', 'family', 'lifespan', 'max_size', 'temperament', 'is_schooling', 'water', 'min_ph', 'max_ph']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'family': forms.Select(attrs={'class': 'form-select'}),
            'lifespan': forms.NumberInput(attrs={'class': 'form-control'}),
            'max_size': forms.NumberInput(attrs={'class': 'form-control', 'step': 0.01}),
            'temperament': forms.Select(attrs={'class': 'form-select'}),
            'is_schooling': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'water': forms.Select(attrs={'class': 'form-select'}),
            'min_ph': forms.NumberInput(attrs={'class': 'form-control', 'step': 0.1}),
            'max_ph': forms.NumberInput(attrs={'class': 'form-control', 'step': 0.1}),
        }

class DecorForm(forms.ModelForm):
    class Meta:
        model = Decor
        fields = ['product', 'material', 'size']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'material': forms.Select(attrs={'class': 'form-select'}),
            'size': forms.TextInput(attrs={'class': 'form-control'}),
        }

class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ['product', 'equipment_type', 'wattage', 'recommended_tank_vol']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'equipment_type': forms.Select(attrs={'class': 'form-select'}),
            'wattage': forms.NumberInput(attrs={'class': 'form-control'}),
            'recommended_tank_vol': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['delivery_address', 'status', 'user', 'total']
        widgets = {
            'delivery_address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Адрес доставки'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'user': forms.Select(attrs={'class': 'form-select'}),
            'total': forms.NumberInput(attrs={'class': 'form-control'})
        }

class OrderDetailsForm(forms.ModelForm):
    class Meta:
        model = OrderDetails
        fields = ['product', 'amount', 'order']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'order': forms.Select(attrs={'class': 'form-select'}),
        }

class FamilyForm(forms.ModelForm):
    class Meta:
        model = Family
        fields = ['title']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название семейства'}),
        }

class EquipmentTypeForm(forms.ModelForm):
    class Meta:
        model = EquipmentType
        fields = ['title']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название типа оборудования'}),
        }

class AnimalCompatibilityForm(forms.ModelForm):
    class Meta:
        model = AnimalCompatibility
        fields = ['animal1', 'animal2', 'compatibility']
        widgets = {
            'animal1': forms.Select(attrs={'class': 'form-select'}),
            'animal2': forms.Select(attrs={'class': 'form-select'}),
            'compatibility': forms.Select(attrs={'class': 'form-select'}),
        }
