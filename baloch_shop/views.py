
from django.shortcuts import render
from .models import Product, Category
from django.shortcuts import render, get_object_or_404

def baloch_shop(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    return render(request, 'home.html', {
        'products': products,
        'categories': categories
    })
    
def product_details(request, id):
    product = get_object_or_404(Product, id=id)

    return render(request, 'details.html', {
        'product': product
    })