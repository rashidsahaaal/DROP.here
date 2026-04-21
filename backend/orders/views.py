from rest_framework import viewsets, permissions, status, decorators
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Cart, CartItem, Order, OrderItem
from .serializers import CartSerializer, CartItemSerializer, OrderSerializer
from products.models import Product

class CartViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def get_cart(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return cart

    def list(self, request):
        cart = self.get_cart(request)
        serializer = CartSerializer(cart)
        return Response(serializer.data)

    @decorators.action(detail=False, methods=['post'], url_path='add')
    def add_item(self, request):
        cart = self.get_cart(request)
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        
        product = get_object_or_404(Product, id=product_id)
        
        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            cart_item.quantity += quantity
        else:
            cart_item.quantity = quantity
        cart_item.save()
        
        return Response({'message': 'Item added to cart'}, status=status.HTTP_200_OK)

    @decorators.action(detail=False, methods=['post'], url_path='update-quantity')
    def update_quantity(self, request):
        cart = self.get_cart(request)
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        
        cart_item = get_object_or_404(CartItem, cart=cart, product_id=product_id)
        if quantity <= 0:
            cart_item.delete()
        else:
            cart_item.quantity = quantity
            cart_item.save()
            
        return Response({'message': 'Quantity updated'})

    @decorators.action(detail=False, methods=['delete'], url_path='remove/(?P<product_id>[0-9]+)')
    def remove_item(self, request, product_id=None):
        cart = self.get_cart(request)
        cart_item = get_object_or_404(CartItem, cart=cart, product_id=product_id)
        cart_item.delete()
        return Response({'message': 'Item removed from cart'}, status=status.HTTP_204_NO_CONTENT)

    @decorators.action(detail=False, methods=['post'], url_path='checkout')
    def checkout(self, request):
        cart = self.get_cart(request)
        if not cart.items.exists():
            return Response({'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Create Order
        order = Order.objects.create(
            buyer=request.user,
            total_price=cart.total_price,
            status='completed',
            full_name=request.data.get('full_name', ''),
            phone_number=request.data.get('phone_number', ''),
            pincode=request.data.get('pincode', ''),
            locality=request.data.get('locality', ''),
            address_line=request.data.get('address_line', ''),
            city_district=request.data.get('city_district', ''),
            state=request.data.get('state', ''),
            landmark=request.data.get('landmark', ''),
            alternate_phone=request.data.get('alternate_phone', ''),
            address_type=request.data.get('address_type', 'home')
        )
        
        # Create OrderItems (Snapshots)
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                product_name=item.product.title,
                price=item.product.price,
                quantity=item.quantity
            )
        
        # Empty Cart
        cart.items.all().delete()
        
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(buyer=self.request.user).order_by('-created_at')
