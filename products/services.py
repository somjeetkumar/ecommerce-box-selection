from .serializers import OrderSerializer,ProductSerializers
from .models import Box
def findPerfactBox(order):
  
  productVolume = 0 # for al product Volume
  totalWeight = 0 # total Weight of all products
  boxes = [] 
  #all boxes Volume and Weight they have gerterthen products Weight [box id , box Volume, box weight]
  for items in order.items.all():
    product = items.product
    if items.quantity > 1:
       return "your quantity is 0"
    totalWeight= totalWeight+ product.weight*items.quantity
    productVolume =productVolume+ (product.length*product.width*product.height)*items.quantity


  box = Box.objects.filter(max_weight__gte = totalWeight)
  if not box.exists():
    return "You don't have a suitable box"
  for box in box:
      boxVolume = box.internal_length*box.internal_width*box.internal_height
      if not boxVolume < productVolume:
        boxes.append({'id':box.id,"Volume":boxVolume,"weight":box.max_weight})

  smallBoxVolume = None
  smallBoxweight = None
  boxId = None
  for box in boxes:
     print(box['Volume'])
    #  print(box.Volume)
     if smallBoxVolume is None and smallBoxweight is None:
        smallBoxVolume = box['Volume']
        smallBoxweight = box['weight']
        boxId = box['id']
     else:
        if smallBoxVolume > box['Volume'] and smallBoxweight >= box['weight']:
            smallBoxVolume = box['Volume']
            smallBoxweight = box['weight']
            boxId = box['id']
        if smallBoxweight > box['weight'] and smallBoxVolume >= box['Volume']:
            smallBoxVolume = box['Volume']
            smallBoxweight = box['weight']
            boxId = box['id']


     if smallBoxVolume < productVolume:
        return "you have not any perfact Box"
  print(boxes)
    
  return {
    "box_id": boxId,
    "box_volume": smallBoxVolume,
    "box_max_weight": smallBoxweight,
    "product_volume": productVolume,
    "product_weight": totalWeight,
}



# def getvolume(h,w,l,q):
#     ProductValume=(h*w*l)*q