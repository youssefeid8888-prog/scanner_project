# scanner_project/products/views.py
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Product
import json
from django.views.decorators.csrf import csrf_exempt


def index(request):
    return render(request, 'products/index.html')

# scanner_project/products/views.py

def search_product(request, query):
    try:
        # التحقق مما إذا كان البحث هو باركود (أرقام فقط)
        if query.isdigit():
            product = Product.objects.get(barcode_id=query)
        else:
            # وإلا، ابحث بالاسم (غير حساس لحالة الأحرف)
            product = Product.objects.get(name__iexact=query)

        return JsonResponse({
            'name': product.name,
            'price': float(product.price)
        })
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)

def scan_product(request, barcode_id):
    try:
        product = Product.objects.get(barcode_id=barcode_id)
        # إرجاع البيانات كـ JSON
        return JsonResponse({
            'name': product.name,
            'price': float(product.price)
        })
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)


@csrf_exempt
def checkout(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            cart = data.get('cart', [])

            for item in cart:
                product = Product.objects.get(barcode_id=item['barcode_id'])
                if product.quantity >= item['quantity']:
                    product.quantity -= item['quantity']
                    product.save()
                else:
                    return JsonResponse({'error': f'الكمية غير كافية لمنتج {product.name}'}, status=400)
            
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'طريقة الطلب غير صالحة'}, status=405)
def invoice(request):
    return render(request, 'products/invoice.html')
    