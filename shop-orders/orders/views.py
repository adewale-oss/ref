import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from orders.models import Order, Product


@require_GET
def product_list(request):
    products = [{"id": p.pk, "name": p.name, "price": str(p.price), "stock": p.stock} for p in Product.objects.order_by("pk")]
    return JsonResponse({"products": products})


@csrf_exempt
@require_POST
def place_order(request):
    data = json.loads(request.body)
    try:
        quantity = int(data.get("quantity", 0))
    except (TypeError, ValueError):
        return JsonResponse({"error": "quantity must be a whole number"}, status=400)
    if quantity < 1:
        return JsonResponse({"error": "quantity must be at least 1"}, status=400)
    try:
        product = Product.objects.get(pk=data.get("product_id"))
    except Product.DoesNotExist:
        return JsonResponse({"error": "product not found"}, status=404)
    if product.stock < quantity:
        return JsonResponse({"error": f"only {product.stock} left"}, status=400)
    product.stock -= quantity
    product.save()
    order = Order.objects.create(product=product, quantity=quantity, total=product.price * quantity)
    return JsonResponse({"order": order.pk, "total": str(order.total), "stock_left": product.stock}, status=201)
