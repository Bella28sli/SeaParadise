from django.shortcuts import render, redirect
from django.core.handlers.wsgi import WSGIRequest
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Order, OrderDetails, Product, Animal, Family, FishTank, Decor, EquipmentType, Equipment, AnimalCompatibility


from .forms import ProductForm, OrderForm, OrderDetailsForm, FamilyForm, AnimalForm, AnimalCompatibilityForm, DecorForm, EquipmentForm, FishTankForm, EquipmentTypeForm

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from django.urls import reverse
from basket.forms import BasketAddProductForm

@login_required
def order_user_list(request):
    # Выбираем все заказы текущего пользователя
    orders = Order.objects.filter(user=request.user).order_by('-order_date')

    # Для каждого заказа получаем позиции
    orders_with_details = []
    for order in orders:
        details = OrderDetails.objects.filter(order=order)
        orders_with_details.append({
            'order': order,
            'details': details
        })

    return render(request, 'order/order_user_list.html', {
        'orders_with_details': orders_with_details
    })


def product_list(request):
    products = Product.objects.all()
    selected_type = request.GET.get("type", "all")
    sort = request.GET.get("sort")
    filters = {}

    if selected_type != "all":
        products = products.filter(type=selected_type)

    if sort == "price_asc":
        products = products.order_by("price")
    elif sort == "price_desc":
        products = products.order_by("-price")

    if selected_type == "animal":
        water = request.GET.get("water")
        temperament = request.GET.get("temperament")
        if water:
            products = products.filter(animal__water=water)
            filters["water"] = water
        if temperament:
            products = products.filter(animal__temperament=temperament)
            filters["temperament"] = temperament

    elif selected_type == "fishtank":
        material = request.GET.get("material")
        shape = request.GET.get("shape")
        if material:
            products = products.filter(fishtank__material=material)
            filters["material"] = material
        if shape:
            products = products.filter(fishtank__shape=shape)
            filters["shape"] = shape

    elif selected_type == "equipment":
        eq_type = request.GET.get("equipment_type")
        if eq_type:
            products = products.filter(equipment__equipment_type_id=eq_type)
            filters["equipment_type"] = eq_type

    elif selected_type == "decor":
        material = request.GET.get("material")
        if material:
            products = products.filter(decor__material=material)
            filters["material"] = material

    context = {
        "products": products,
        "selected_type": selected_type,
        "filters": filters,
        "sort": sort,
    }
    return render(request, "product_list.html", context)


def catalog(request):
    products = Product.objects.all()
    selected_type = request.GET.get("type", "all")
    sort = request.GET.get("sort")
    filters = {}

    # основной фильтр
    if selected_type != "all":
        products = products.filter(type=selected_type)

    # сортировка
    if sort == "price_asc":
        products = products.order_by("price")
    elif sort == "price_desc":
        products = products.order_by("-price")

    # доп. фильтры
    if selected_type == "animal":
        water = request.GET.get("water")
        temperament = request.GET.get("temperament")
        if water:
            products = products.filter(animal__water=water)
            filters["water"] = water
        if temperament:
            products = products.filter(animal__temperament=temperament)
            filters["temperament"] = temperament

    elif selected_type == "fishtank":
        material = request.GET.get("material")
        shape = request.GET.get("shape")
        if material:
            products = products.filter(fishtank__material=material)
            filters["material"] = material
        if shape:
            products = products.filter(fishtank__shape=shape)
            filters["shape"] = shape

    elif selected_type == "equipment":
        eq_type = request.GET.get("equipment_type")
        if eq_type:
            products = products.filter(equipment__equipment_type_id=eq_type)
            filters["equipment_type"] = eq_type

    elif selected_type == "decor":
        material = request.GET.get("material")
        if material:
            products = products.filter(decor__material=material)
            filters["material"] = material

    context = {
        "products": products,
        "selected_type": selected_type,
        "filters": filters,
        "sort": sort,
    }    
    return render(request, "catalog.html", context)

def faq(request):
    return render(request, 'faq.html')

def home(request):
    return render(request, 'home.html')

def contacts(request):
    return render(request, 'contacts.html')

def about(request):
    return render(request, "about.html")

def basket(request):
    return render(request, "basket.html")


class OrderListView(ListView):
    model = Order
    template_name = 'order/order_list.html'
    context_object_name = 'orders'

class OrderDetailView(DetailView):
    model = Order
    template_name = 'order/order_detail.html'
    context_object_name = 'order'


class OrderDetailsListView(ListView):
    model = OrderDetails
    template_name = 'orderdetails/orderdetails_list.html'
    context_object_name = 'orderdetails'

class OrderDetailsDetailView(DetailView):
    model = OrderDetails
    template_name = 'orderdetails/order_details_detail.html'
    context_object_name = 'order_details'


class ProductListView(ListView):
    model = Product
    template_name = 'product/product_list.html'
    context_object_name = 'products'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'product/product_detail.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_basket'] = BasketAddProductForm()
        return context


class AnimalListView(ListView):
    model = Animal
    template_name = 'animal/animal_list.html'
    context_object_name = 'animals'

class AnimalDetailView(DetailView):
    model = Animal
    template_name = 'animal/animal_detail.html'
    context_object_name = 'animal'


class FamilyListView(ListView):
    model = Family
    template_name = 'family/family_list.html'
    context_object_name = 'families'


class FishTankListView(ListView):
    model = FishTank
    template_name = 'fishtank/fishtank_list.html'
    context_object_name = 'fishtanks'

class FishTankDetailView(DetailView):
    model = FishTank
    template_name = 'fishtank/fishtank_detail.html'
    context_object_name = 'fishtank'


class DecorListView(ListView):
    model = Decor
    template_name = 'decor/decor_list.html'
    context_object_name = 'decors'

class DecorDetailView(DetailView):
    model = Decor
    template_name = 'decor/decor_detail.html'
    context_object_name = 'decor'


class EquipmentTypeListView(ListView):
    model = EquipmentType
    template_name = 'equipmenttype/equipmenttype_list.html'
    context_object_name = 'equipmenttypes'


class EquipmentListView(ListView):
    model = Equipment
    template_name = 'equipment/equipment_list.html'
    context_object_name = 'equipments'

class EquipmentDetailView(DetailView):
    model = Equipment
    template_name = 'equipment/equipment_detail.html'
    context_object_name = 'equipment'


class AnimalCompatibilityListView(ListView):
    model = AnimalCompatibility
    template_name = 'animalcompatibility/animalcompatibility_list.html'
    context_object_name = 'animalcompatibilities'

class AnimalCompatibilityDetailView(DetailView):
    model = AnimalCompatibility
    template_name = 'animalcompatibility/animalcompatibility_detail.html'
    context_object_name = 'animal_compatibility'




class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('product_list')

class OrderCreateView(CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'order/order_form.html'
    success_url = reverse_lazy('order_list')

class OrderDetailsCreateView(CreateView):
    model = OrderDetails
    form_class = OrderDetailsForm
    template_name = 'orderdetails/orderdetails_form.html'
    success_url = reverse_lazy('order_list')  

class FamilyCreateView(CreateView):
    model = Family
    form_class = FamilyForm
    template_name = 'family/family_form.html'
    success_url = reverse_lazy('family_list')

class AnimalCreateView(CreateView):
    model = Animal
    form_class = AnimalForm
    template_name = 'animal/animal_form.html'
    success_url = reverse_lazy('animal_list')

class AnimalCompatibilityCreateView(CreateView):
    model = AnimalCompatibility
    form_class = AnimalCompatibilityForm
    template_name = 'animalcompatibility/animalcompatibility_form.html'
    success_url = reverse_lazy('animalcompatibility_list')

class DecorCreateView(CreateView):
    model = Decor
    form_class = DecorForm
    template_name = 'decor/decor_form.html'
    success_url = reverse_lazy('decor_list')

class EquipmentCreateView(CreateView):
    model = Equipment
    form_class = EquipmentForm
    template_name = 'equipment/equipment_form.html'
    success_url = reverse_lazy('equipment_list')

class FishTankCreateView(CreateView):
    model = FishTank
    form_class = FishTankForm
    template_name = 'fishtank/fishtank_form.html'
    success_url = reverse_lazy('fishtank_list')


class EquipmentTypeCreateView(CreateView):
    model = EquipmentType
    form_class = EquipmentTypeForm
    template_name = 'equipmenttype/equipmenttype_form.html'
    success_url = reverse_lazy('equipmenttype_list')

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('product_list')

class OrderUpdateView(UpdateView):
    model = Order
    form_class = OrderForm
    template_name = 'order/order_form.html'
    success_url = reverse_lazy('order_list')

class OrderDetailsUpdateView(UpdateView):
    model = OrderDetails
    form_class = OrderDetailsForm
    template_name = 'orderdetails/orderdetails_form.html'
    success_url = reverse_lazy('orderdetails_list')

class FamilyUpdateView(UpdateView):
    model = Family
    form_class = FamilyForm
    template_name = 'family/family_form.html'
    success_url = reverse_lazy('family_list')

class AnimalUpdateView(UpdateView):
    model = Animal
    form_class = AnimalForm
    template_name = 'animal/animal_form.html'
    success_url = reverse_lazy('animal_list')

class AnimalCompatibilityUpdateView(UpdateView):
    model = AnimalCompatibility
    form_class = AnimalCompatibilityForm
    template_name = 'animalcompatibility/animalcompatibility_form.html'
    success_url = reverse_lazy('animalcompatibility_list')

class DecorUpdateView(UpdateView):
    model = Decor
    form_class = DecorForm
    template_name = 'decor/decor_form.html'
    success_url = reverse_lazy('decor_list')

class EquipmentUpdateView(UpdateView):
    model = Equipment
    form_class = EquipmentForm
    template_name = 'equipment/equipment_form.html'
    success_url = reverse_lazy('equipment_list')

class FishTankUpdateView(UpdateView):
    model = FishTank
    form_class = FishTankForm
    template_name = 'fishtank/fishtank_form.html'
    success_url = reverse_lazy('fishtank_list')


class EquipmentTypeUpdateView(UpdateView):
    model = EquipmentType
    form_class = EquipmentTypeForm
    template_name = 'equipmenttype/equipmenttype_form.html'
    success_url = reverse_lazy('equipmenttype_list')


class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'product/product_delete.html'
    success_url = reverse_lazy('product_list')

class OrderDeleteView(DeleteView):
    model = Order
    template_name = 'order/order_delete.html'
    success_url = reverse_lazy('order_list')

class OrderDetailsDeleteView(DeleteView):
    model = OrderDetails
    template_name = 'orderdetails/orderdetails_delete.html'
    success_url = reverse_lazy('order_list')

class FamilyDeleteView(DeleteView):
    model = Family
    template_name = 'family/family_delete.html'
    success_url = reverse_lazy('family_list')

class AnimalDeleteView(DeleteView):
    model = Animal
    template_name = 'animal/animal_delete.html'
    success_url = reverse_lazy('animal_list')

class AnimalCompatibilityDeleteView(DeleteView):
    model = AnimalCompatibility
    template_name = 'animalcompatibility/animalcompatibility_delete.html'
    success_url = reverse_lazy('animalcompatibility_list')

class DecorDeleteView(DeleteView):
    model = Decor
    template_name = 'decor/decor_delete.html'
    success_url = reverse_lazy('decor_list')

class EquipmentDeleteView(DeleteView):
    model = Equipment
    template_name = 'equipment/equipment_delete.html'
    success_url = reverse_lazy('equipment_list')

class FishTankDeleteView(DeleteView):
    model = FishTank
    template_name = 'fishtank/fishtank_delete.html'
    success_url = reverse_lazy('fishtank_list')


class EquipmentTypeDeleteView(DeleteView):
    model = EquipmentType
    template_name = 'equipmenttype/equipmenttype_delete.html'
    success_url = reverse_lazy('equipmenttype_list')