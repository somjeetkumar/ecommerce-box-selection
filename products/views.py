from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from .models import Box,Product, Order,OrderItem
from .serializers import BoxSerializers,ProductSerializers,OrderSerializer,OrderItemSerializer
from .services import findPerfactBox
# Create your views here.

class BoxView(APIView):

  def get(self,request):
    box = Box.objects.all()
    return Response(BoxSerializers(box,many=True).data, status=status.HTTP_200_OK)

  def post(self,request):
    Serializers = BoxSerializers(data=request.data)
    if Serializers.is_valid():
      Serializers.save()
      return Response(Serializers.data, status=status.HTTP_201_CREATED)

    return Response(Serializers.errors,status=status.HTTP_400_BAD_REQUEST)

  
    

    
class ProductView(APIView):

  def get(self,request):
    product = Product.objects.all()
    return Response(ProductSerializers(product,many=True).data, status=status.HTTP_200_OK)

  def post(self,request):
    Serializers = ProductSerializers(data=request.data)
    if Serializers.is_valid():
      Serializers.save()
      return Response(Serializers.data, status=status.HTTP_201_CREATED)

    return Response(Serializers.errors,status=status.HTTP_400_BAD_REQUEST)






class OrderCreateView(APIView):

  def get(self,request):
    order = Order.objects.all().prefetch_related("items")
    return Response(OrderSerializer(order,many=True).data, status=status.HTTP_200_OK)


  def post(self,request):
    order = Order.objects.create()
    order_item = request.data.get("items",[])

    for item in order_item:
      OrderItem.objects.create(
        order=order,
        product_id=item["product"],
        quantity=item["quantity"],
      )
    serializer = OrderSerializer(order)
    return Response(serializer.data,status=status.HTTP_200_OK)
  

    


    

class recommend_boxView(APIView):
  def get(self,request,id):
    order = Order.objects.get(id=id)
    box = findPerfactBox(order)
    return Response(box,status=status.HTTP_200_OK)
