from django.shortcuts import render
from django.http import HttpResponseBadRequest, JsonResponse
from rest_framework.decorators import api_view
from .models import Order
from .decorators import check_token



ACCEPTED_TOKEN = ("omni_pretest_token")


@api_view(["POST"])
@check_token
def import_order(request):
    try:
        order_number = request.data.get("order_number")
        total_price = request.data.get("total_price")
        created_time = request.data.get("created_time")
        updated_time = request.data.get("updated_time")

        if not all([order_number, total_price, created_time, updated_time]):
            return JsonResponse({'error': 'Missing required fields'}, status = 400)

        order = Order.objects.create(
            order_number = order_number,
            total_price  = total_price,
            created_time = created_time,
            updated_time = updated_time
        )

        return JsonResponse({'message': 'Order created successfully', 'id': order.id}, status = 200)

    except Exception as e:
        return JsonResponse({'error': str(e)}, status = 400)