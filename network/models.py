from django.db import models
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _

class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name=_("Название"))
    model = models.CharField(max_length=255, verbose_name=_("Модель"))
    release_date = models.DateField(verbose_name=_("Дата выхода на рынок"))

    class Meta:
        verbose_name = _("Продукт")
        verbose_name_plural = _("Продукты")

    def __str__(self):
        return f"{self.name} ({self.model})"

class NetworkNode(models.Model):
    class NodeType(models.TextChoices):
        FACTORY = 'factory', _("Завод")
        RETAIL = 'retail', _("Розничная сеть")
        ENTREPRENEUR = 'entrepreneur', _("Индивидуальный предприниматель")

    type = models.CharField(max_length=20, choices=NodeType.choices, verbose_name=_("Тип звена"))
    name = models.CharField(max_length=255, verbose_name=_("Название"))
    email = models.EmailField(verbose_name=_("Email"))
    country = models.CharField(max_length=100, verbose_name=_("Страна"))
    city = models.CharField(max_length=100, verbose_name=_("Город"))
    street = models.CharField(max_length=100, verbose_name=_("Улица"))
    house_number = models.CharField(max_length=20, verbose_name=_("Номер дома"))
    products = models.ManyToManyField(Product, blank=True, related_name="nodes", verbose_name=_("Продукты"))
    supplier = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='clients', verbose_name=_("Поставщик"))
    debt_to_supplier = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)], default=0, verbose_name=_("Задолженность перед поставщиком"))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("Создано"))

    class Meta:
        verbose_name = _("Звено сети")
        verbose_name_plural = _("Звенья сети")

    def __str__(self):
        return f"{self.name} — {self.get_type_display()}"

    @property
    def level(self) -> int:
        """Вычисляем уровень как длину цепочки поставщиков до корня."""
        lvl = 0
        seen = set()
        node = self
        while node and node.pk and node.supplier_id and node.supplier_id not in seen:
            seen.add(node.pk)
            lvl += 1
            node = node.supplier
        return lvl
