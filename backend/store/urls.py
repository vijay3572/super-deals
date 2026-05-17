from django.urls import path
from .views import (
    get_products,
    create_order,
    contact_view,
    get_product,
    create_shipping
)

urlpatterns = [
    path('products/', get_products),

    path('products/<int:id>/', get_product),

    # FIXED
    path('create-order/', create_order),

    path('shipping/', create_shipping),

    path('contact/', contact_view),
]