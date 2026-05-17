from django.contrib import admin

from .models import (
    Product,
    Order,
    OrderItem,
    ShippingAddress,
    Contact
)

from .utils import send_whatsapp_message


# =========================================
# PRODUCT ADMIN
# =========================================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "brand",
        "category",
        "price",
        "stock",
        "rating",
        "discount",
        "created_at"
    )

    search_fields = (
        "name",
        "brand",
        "category"
    )

    list_filter = (
        "category",
        "brand"
    )

    list_editable = (
        "price",
        "stock",
        "rating",
        "discount"
    )


# =========================================
# ORDER ADMIN
# =========================================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "get_customer",
        "total_price",
        "payment_method",
        "payment_status",
        "order_status",
        "created_at"
    )

    list_filter = (
        "payment_method",
        "payment_status",
        "order_status"
    )

    search_fields = (
        "id",
    )

    list_editable = (
        "order_status",
        "payment_status"
    )

    # =========================================
    # CUSTOMER NAME
    # =========================================
    def get_customer(self, obj):

        shipping = ShippingAddress.objects.filter(
            order=obj
        ).first()

        if shipping:
            return shipping.full_name

        return "No Customer"

    get_customer.short_description = "Customer"

    # =========================================
    # AUTO WHATSAPP MESSAGE
    # =========================================
    def save_model(self, request, obj, form, change):

        old_status = None

        # CHECK OLD STATUS
        if obj.pk:

            try:
                old_order = Order.objects.get(pk=obj.pk)
                old_status = old_order.order_status

            except:
                pass

        # SAVE ORDER
        super().save_model(request, obj, form, change)

        # IF STATUS CHANGED
        if old_status != obj.order_status:

            shipping = ShippingAddress.objects.filter(
                order=obj
            ).first()

            if shipping:

                try:

                    send_whatsapp_message(
                        shipping.phone,
                        shipping.full_name,
                        obj.order_status
                    )

                    self.message_user(
                        request,
                        "WhatsApp message sent successfully ✅"
                    )

                except Exception as e:

                    self.message_user(
                        request,
                        f"WhatsApp send failed: {str(e)}"
                    )


# =========================================
# ORDER ITEM ADMIN
# =========================================
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "get_customer_name",
        "order",
        "product",
        "quantity",
        "get_total_amount",
        "created_at"
    )

    search_fields = (
        "product__name",
    )

    def get_customer_name(self, obj):

        shipping = ShippingAddress.objects.filter(
            order=obj.order
        ).first()

        if shipping:
            return shipping.full_name

        return "No Customer"

    get_customer_name.short_description = "Customer"

    def get_total_amount(self, obj):

        return obj.product.price * obj.quantity

    get_total_amount.short_description = "Total Amount"


# =========================================
# SHIPPING ADDRESS ADMIN
# =========================================
@admin.register(ShippingAddress)
class ShippingAddressAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "full_name",
        "phone",
        "city",
        "pincode",
        "payment_method",
        "amount",
        "created_at"
    )

    search_fields = (
        "full_name",
        "phone",
        "city"
    )

    list_filter = (
        "city",
        "payment_method"
    )


# =========================================
# CONTACT ADMIN
# =========================================
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "email",
        "created_at"
    )

    search_fields = (
        "name",
        "email"
    )