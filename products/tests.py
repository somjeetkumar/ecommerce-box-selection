from decimal import Decimal
from django.test import TestCase
from .models import Product, Box, Order, OrderItem
from .services import findPerfactBox


class FindPerfectBoxTest(TestCase):

    def test_find_perfect_box(self):

        product = Product.objects.create(
            name="Laptop",
            length=Decimal("30.00"),
            width=Decimal("20.00"),
            height=Decimal("5.00"),
            weight=Decimal("3.00"),
        )
        box1 = Box.objects.create(
            internal_length=Decimal("20.00"),
            internal_width=Decimal("20.00"),
            internal_height=Decimal("10.00"),
            max_weight=Decimal("5.00"),
            cost=Decimal("500.00"),
        )
        box2 = Box.objects.create(
            internal_length=Decimal("40.00"),
            internal_width=Decimal("30.00"),
            internal_height=Decimal("20.00"),
            max_weight=Decimal("10.00"),
            cost=Decimal("400.00"),
        )

        order = Order.objects.create()
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
        )
        result = findPerfactBox(order)
        self.assertIsNotNone(result)
