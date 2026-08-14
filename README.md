## Overview 
`Django/DRF system` When a customer places an order, the warehouse team needs to know which shipping box should be used. Each product has dimensions and weight. Each box has internal dimensions, maximum weight capacity, and cost


## Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
django-admin startproject E_Commerce
cd E_Commerce
python manage.py makemigrations
python manage.py  migrate
python manage.py runserver
```

## Project Structure
- `settings.py` - all project related settings
- `serializers.py` - API serialization
- `views.py` — API Views
- `urls.py` — API links or urls
- `service.py` — box perfact find logic



## Box Selection Approach
- create an function ni services.py called findPerfactBox. function receives an Order (order items)

- make 3 vaiables   
`productVolume  # for al product Volume`
`totalWeight  # total Weight of all products`
`boxes = [] 
  #all boxes Volume and Weight they have gerterthen products Weight [box id , box Volume, box weight]`

- get all order items using `order.items.all()` and then get there product and count `totalWeight` and `productVolume` and store in 

- then find box with greater weight of totalWeight (producte`s weight )

-find boxes Volume and `append` in boxes[] 

-then find perfact box according matachind weight and Volume and return