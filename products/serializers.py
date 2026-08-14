from rest_framework import serializers
from .models import Box,Order,Product,OrderItem



class ProductSerializers(serializers.ModelSerializer):
  class Meta:
    model = Product
    fields = '__all__'




class BoxSerializers(serializers.ModelSerializer):
  class Meta:
    model = Box
    fields = '__all__'



class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["id","product","quantity",]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ["id","created_at","items",]    






















#         [
#   {
#     "id": 1,
#     "created_at": "2026-08-13T11:29:27.617250Z",
#     "items": []
#   },
#   {
#     "id": 2,
#     "created_at": "2026-08-13T11:29:35.844138Z",
#     "items": [
#       {
#         "id": 1,
#         "product": 1,
#         "quantity": 2
#       },
#       {
#         "id": 2,
#         "product": 2,
#         "quantity": 1
#       }
#     ]
#   },
#   {
#     "id": 3,
#     "created_at": "2026-08-13T11:30:20.344303Z",
#     "items": [
#       {
#         "id": 3,
#         "product": 1,
#         "quantity": 2
#       },
#       {
#         "id": 4,
#         "product": 2,
#         "quantity": 1
#       }
#     ]
#   }
# ]