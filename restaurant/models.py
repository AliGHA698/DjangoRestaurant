from django.db import models


class Chef(models.Model):
    chef_name = models.CharField(max_length=100)
    chef_family = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.chef_name} {self.chef_family}"


class Food(models.Model):
    food_name = models.CharField(max_length=100)

    def __str__(self):
        return self.food_name


class Customer(models.Model):
    customer_name = models.CharField(max_length=100)
    customer_family = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.customer_name} {self.customer_family}"


class Order(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="orders"
    )

    food = models.ForeignKey(
        Food,
        on_delete=models.CASCADE,
        related_name="orders"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["customer", "food"],
                name="unique_customer_food"
            )
        ]

    def __str__(self):
        return f"{self.customer} - {self.food}"


class OrderComplete(models.Model):
    chef = models.ForeignKey(
        Chef,
        on_delete=models.CASCADE,
        related_name="completed_orders"
    )

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="completion"
    )

    def __str__(self):
        return f"{self.chef} - {self.order}"