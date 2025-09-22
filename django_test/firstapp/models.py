from django.db import models
from django.contrib.auth.models import User

# Create your models here.
from django.db import models


class Product(models.Model):
    title = models.CharField(max_length=50, verbose_name="Название", default="")
    description = models.CharField(max_length=500, verbose_name="Описание", default="", blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена", default=0)
    stock_amount = models.IntegerField(verbose_name="Количество на складе", default=0)
    photo = models.ImageField(upload_to='image/%Y/%m/%d', null=True, blank=True, verbose_name="Фото" )
    type = models.CharField(
        max_length=20,
        choices=[
            ("animal", "Животное"),
            ("decor", "Декор"),
            ("equipment", "Оборудование"),
            ("fishtank", "Аквариум"),
        ],
        verbose_name="Тип товара",
        default="animal"
    )

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return f"{self.title} ({self.get_type_display()})"

    def __repr__(self):
        return f"<Product {self.id}: {self.title}>"


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    status = models.CharField(
        max_length=20,
        choices=[
            ("processing", "В обработке"),
            ("sent", "Отправлен"),
            ("completed", "Завершён"),
            ("canceled", "Отменён"),
        ],
        verbose_name="Статус",
        default="processing"
    )
    total = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Итоговая сумма", default=0)
    order_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата заказа")
    delivery_address = models.CharField(max_length=50, verbose_name="Адрес доставки", default="")

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

    def __str__(self):
        return f"Заказ №{self.id} от {self.user}"

    def __repr__(self):
        return f"<Order {self.id}: {self.status}>"


class OrderDetails(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name="Заказ")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Товар")
    amount = models.IntegerField(verbose_name="Количество", default=1)

    class Meta:
        verbose_name = "Деталь заказа"
        verbose_name_plural = "Детали заказа"

    def __str__(self):
        return f"{self.product} × {self.amount}"

    def __repr__(self):
        return f"<OrderDetails {self.id}: {self.product} x {self.amount}>"
    

class Family(models.Model):
    title = models.CharField(
        max_length=50,
        verbose_name="Семейство",
        default=""
    )

    class Meta:
        verbose_name = "Семейство рыб"
        verbose_name_plural = "Семейства рыб"

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"<Family {self.id}: {self.title}>"


class Animal(models.Model):
    product = models.OneToOneField("Product", on_delete=models.CASCADE, verbose_name="Товар")
    family = models.ForeignKey(Family, on_delete=models.PROTECT, verbose_name="Семейство")
    lifespan = models.IntegerField(verbose_name="Продолжительность жизни (лет)", default=1)
    max_size = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Максимальный размер (см)", default=1)
    temperament = models.CharField(
        max_length=20,
        choices=[("peaceful", "Мирный"), ("aggressive", "Агрессивный"), ("neutral", "Нейтральный")],
        verbose_name="Темперамент",
        default="peaceful"
    )
    is_schooling = models.BooleanField(verbose_name="Стайная рыба", default=True)
    min_ph = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="Мин. pH", default=6.0)
    max_ph = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="Макс. pH", default=8.0)
    water = models.CharField(
        max_length=20,
        choices=[("fresh", "Пресная"), ("marine", "Морская")],
        verbose_name="Тип воды",
        default="fresh"
    )

    class Meta:
        verbose_name = "Животное"
        verbose_name_plural = "Животные"

    def __str__(self):
        return f"{self.product.title} ({self.family.title})"

    def __repr__(self):
        return f"<Animal {self.id}: {self.product.title}>"


class AnimalCompatibility(models.Model):
    animal1 = models.ForeignKey(Animal, related_name="compatibility_from", on_delete=models.CASCADE)
    animal2 = models.ForeignKey(Animal, related_name="compatibility_to", on_delete=models.CASCADE)
    compatibility = models.CharField(
        max_length=20,
        choices=[
            ("compatible", "Совместимы"),
            ("incompatible", "Несовместимы"),
            ("caution", "С осторожностью"),
        ],
        verbose_name="Совместимость",
        default="compatible"
    )

    class Meta:
        verbose_name = "Совместимость животных"
        verbose_name_plural = "Совместимости животных"

    def __str__(self):
        return f"{self.animal1} ↔ {self.animal2} ({self.get_compatibility_display()})"

    def __repr__(self):
        return f"<Compatibility {self.id}: {self.animal1} - {self.animal2}>"


class Decor(models.Model):
    product = models.OneToOneField("Product", on_delete=models.CASCADE, verbose_name="Товар")
    material = models.CharField(
        max_length=20,
        choices=[
            ("plastic", "Пластик"),
            ("ceramic", "Керамика"),
            ("wood", "Дерево"),
            ("stone", "Камень"),
            ("glass", "Стекло"),
        ],
        verbose_name="Материал",
        default="plastic"
    )
    size = models.CharField(max_length=50, verbose_name="Размер", default="")

    class Meta:
        verbose_name = "Декор"
        verbose_name_plural = "Декор"

    def __str__(self):
        return f"{self.product.title} ({self.get_material_display()})"

    def __repr__(self):
        return f"<Decor {self.id}: {self.product.title}>"


class EquipmentType(models.Model):
    title = models.CharField(max_length=50, verbose_name="Тип оборудования", default="")

    class Meta:
        verbose_name = "Тип оборудования"
        verbose_name_plural = "Типы оборудования"

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"<EquipmentType {self.id}: {self.title}>"


class Equipment(models.Model):
    product = models.OneToOneField("Product", on_delete=models.CASCADE, verbose_name="Товар")
    equipment_type = models.ForeignKey(EquipmentType, on_delete=models.PROTECT, verbose_name="Тип оборудования")
    wattage = models.IntegerField(verbose_name="Мощность (Вт)", default=0)
    recommended_tank_vol = models.IntegerField(verbose_name="Рекомендуемый объём аквариума (л)", default=0)

    class Meta:
        verbose_name = "Оборудование"
        verbose_name_plural = "Оборудование"

    def __str__(self):
        return f"{self.product.title} ({self.equipment_type})"

    def __repr__(self):
        return f"<Equipment {self.id}: {self.product.title}>"


class FishTank(models.Model):
    product = models.OneToOneField("Product", on_delete=models.CASCADE, verbose_name="Товар")
    volume = models.IntegerField(verbose_name="Объём (л)", default=0)
    material = models.CharField(
        max_length=20,
        choices=[("glass", "Стекло"), ("acrylic", "Акрил")],
        verbose_name="Материал",
        default="glass"
    )
    shape = models.CharField(
        max_length=20,
        choices=[
            ("rectangular", "Прямоугольный"),
            ("round", "Круглый"),
            ("panoramic", "Панорамный"),
            ("corner", "Угловой"),
            ("else", "Другое"),
        ],
        verbose_name="Форма",
        default="rectangular"
    )

    class Meta:
        verbose_name = "Аквариум"
        verbose_name_plural = "Аквариумы"

    def __str__(self):
        return f"{self.product.title} ({self.volume} л)"

    def __repr__(self):
        return f"<FishTank {self.id}: {self.product.title}>"

