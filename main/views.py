from django.shortcuts import render
from django.http import JsonResponse
from django.core.cache import cache
from django.views.decorators.cache import cache_page
import datetime

# Create your views here.

def time_view(request):
    # here we will return the server time and this a low level cache code implementation with the use of get/set
    cached_time = cache.get('the_time')
    if cached_time:
        return JsonResponse({'cached': True, 'time':cached_time})
    
    present_time = str(datetime.datetime.now().time())
    cache.set("the_time", present_time, timeout=10) # this is timeout for cache part
    return JsonResponse({'cached':False, 'time':present_time})

    
# this is a view-level cache 
@cache_page(12)
def decorator_time_view(request):
    # this is the view level cache which is using the decorator
    present_time = str(datetime.datetime.now().time())
    return JsonResponse({'time': present_time})


# this is a view about the cache multiple keys, like the cache list for example
def product_list_view(request):
    products = cache.get('products')
    
    if products:
        return JsonResponse({'cached':True, 'products':products})
    
    products = ['laptop', 'mobile', 'tv', 'radio']
    cache.set('products', products, timeout=14)
    return JsonResponse({'cached':False, 'products':products})
    
    

