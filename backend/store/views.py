from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User

from .models import (
    Product,
    Order,
    OrderItem,
    ShippingAddress,
    Contact
)

from .serializers import (
    ProductSerializer,
    ShippingAddressSerializer
)


# =========================================
# GET ALL PRODUCTS
# =========================================
@api_view(['GET'])
def get_products(request):

    try:
        products = Product.objects.all().order_by("-id")

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)

    except Exception as e:

        return Response({
            "success": False,
            "error": str(e)
        }, status=400)


# =========================================
# SINGLE PRODUCT
# =========================================
@api_view(['GET'])
def get_product(request, id):

    try:

        product = Product.objects.get(id=id)

        serializer = ProductSerializer(product)

        return Response(serializer.data)

    except Product.DoesNotExist:

        return Response({
            "success": False,
            "message": "Product not found"
        }, status=404)


# =========================================
# CREATE ORDER
# =========================================
@api_view(['POST'])
def create_order(request):

    try:

        data = request.data

        # TEMP USER
        user = User.objects.first()

        # PAYMENT METHOD
        payment_method = data.get("payment_method", "COD")

        # CREATE ORDER
        order = Order.objects.create(
            user=user,
            total_price=data['total_price'],
            payment_method=payment_method,
            payment_status=False if payment_method == "COD" else True
        )

        # =========================================
        # SAVE ORDER ITEMS
        # =========================================
        for item in data['items']:

            product = Product.objects.get(id=item['id'])

            quantity = item.get('quantity', 1)

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity
            )

        # =========================================
        # SAVE SHIPPING ADDRESS
        # =========================================
        ShippingAddress.objects.create(
            order=order,
            full_name=data['name'],
            phone=data['phone'],
            address=data['address'],
            city=data['city'],
            pincode=data['pincode']
        )

        return Response({
            "success": True,
            "message": "Order placed successfully",
            "order_id": order.id
        })

    except Exception as e:

        return Response({
            "success": False,
            "error": str(e)
        }, status=400)


# =========================================
# CREATE SHIPPING
# =========================================
@api_view(['POST'])
def create_shipping(request):

    try:

        serializer = ShippingAddressSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({
                "success": True,
                "message": "Shipping address saved"
            })

        return Response({
            "success": False,
            "errors": serializer.errors
        }, status=400)

    except Exception as e:

        return Response({
            "success": False,
            "error": str(e)
        }, status=400)


# =========================================
# CONTACT FORM
# =========================================
@api_view(['POST'])
def contact_view(request):

    try:

        data = request.data

        Contact.objects.create(
            name=data.get('name'),
            email=data.get('email'),
            message=data.get('message')
        )

        return Response({
            "success": True,
            "message": "Message saved successfully"
        })

    except Exception as e:

        return Response({
            "success": False,
            "error": str(e)
        }, status=400)


# =========================================
# PRODUCT LIST
# =========================================
@api_view(["GET"])
def product_list(request):

    try:

        products = Product.objects.all()

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)

    except Exception as e:

        return Response({
            "success": False,
            "error": str(e)
        }, status=400)


# =========================================
# PRODUCT DETAIL
# =========================================
@api_view(["GET"])
def product_detail(request, id):

    try:

        product = Product.objects.get(id=id)

        serializer = ProductSerializer(product)

        return Response(serializer.data)

    except Product.DoesNotExist:

        return Response({
            "success": False,
            "message": "Product not found"
        }, status=404)