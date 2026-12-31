from django.db import models


class Order(models.Model):
    # Statuses are stored lower-case. Anything else is a data problem.
    STATUSES = ["new", "packed", "shipped", "delivered", "cancelled"]

    order_ref = models.CharField(max_length=20, unique=True)
    customer = models.CharField(max_length=80)
    placed_at = models.DateTimeField()
    status = models.CharField(max_length=20, default="new")

    class Meta:
        ordering = ["placed_at", "id"]

    def __str__(self):
        return self.order_ref


class OrderLine(models.Model):
    order = models.ForeignKey(Order, related_name="lines", on_delete=models.CASCADE)
    sku = models.CharField(max_length=20)
    qty = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
