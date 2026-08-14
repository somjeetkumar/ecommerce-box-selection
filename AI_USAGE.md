# AI_USAGE.md

## AI Tools Used
ChatGpt

## Prompts Used
- I have this assignment PDF. First explain me properly
- According to this assignment I want to make it using Django and DRF. Tell me what tech stack and project structure I should use.
- Give me only Django DRF setup code for this project. Don't give me other project related code yet.
- In box selection process i will get an productes and there quentity then i have to get there total volume and total weight then filter all box that should greater weight from the productes weight and find there volume and save in list all box teh find perfact match that have perfact volume according the productes and weight capecity
- should i conect its APIs  with react or not 

- is it perfact for order and its item make 
`
def post(self,request):
   order = Order.objects.create() 
   order_item = request.data.get("items") 
   for item in order_item: 
     OrderItem.objects.create( order=order product_id=item["product"], quantity=item["quantity"] ) 
   serializer = OrderSerializer(order) 
   return Response(serializer.data,status=status.HTTP_200_OK)
   `

## Output Accepted
- i use for batter understanding my tasks and its requirement
-  DRF setup guidance
- Used the explanation of the project structure to decide where to keep models, serializers, views, URLs .
- what will the process for box search and what is requrments for box search.
- understand how to create an Order and its OrderItems from the request data.
-  some Django ORM explanations while working on the box filtering logic.
- Used explanations when I did not understand some Python/Django code.
