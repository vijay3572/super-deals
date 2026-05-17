from django.db import models
from django.contrib.auth.models import User


# =========================================
# PRODUCT MODEL
# =========================================
class Product(models.Model):

    CATEGORY_CHOICES = (
        ("mobile", "Mobile"),
        ("laptop", "Laptop"),
        ("earbuds", "Earbuds"),
        ("watch", "Smart Watch"),
        ("tablet", "Tablet"),
    )

    name = models.CharField(max_length=200)

    price = models.IntegerField()

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    image = models.URLField()

    image2 = models.URLField(blank=True, null=True)
    image3 = models.URLField(blank=True, null=True)
    image4 = models.URLField(blank=True, null=True)

    brand = models.CharField(
        max_length=100,
        default="TechVibe"
    )

    description = models.TextField()

    specifications = models.TextField(
        blank=True,
        null=True
    )

    stock = models.IntegerField(default=10)

    rating = models.FloatField(default=4.5)

    discount = models.IntegerField(default=0)

    buyers = models.IntegerField(default=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# =========================================
# ORDER MODEL
# =========================================
class Order(models.Model):

    PAYMENT_CHOICES = (
        ("COD", "Cash On Delivery"),
        ("UPI", "UPI"),
        ("CARD", "Card"),
    )

    STATUS_CHOICES = (
        ("Pending", "Pending"),
        ("Confirmed", "Confirmed"),
        ("Shipped", "Shipped"),
        ("Delivered", "Delivered"),
        ("Cancelled", "Cancelled"),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    total_price = models.IntegerField()

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES,
        default="COD"
    )

    payment_status = models.BooleanField(default=False)

    order_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Order #{self.id}"


# =========================================
# ORDER ITEM MODEL
# =========================================
class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField(default=1)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"


# =========================================
# SHIPPING ADDRESS MODEL
# =========================================
class ShippingAddress(models.Model):

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(max_length=200)

    phone = models.CharField(max_length=15)

    address = models.TextField()

    city = models.CharField(max_length=100)

    pincode = models.CharField(max_length=10)

    payment_method = models.CharField(
        max_length=20,
        default="COD"
    )

    amount = models.IntegerField(default=0)

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.full_name


# =========================================
# CONTACT MODEL
# =========================================
class Contact(models.Model):

    name = models.CharField(max_length=200)

    email = models.EmailField()

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name