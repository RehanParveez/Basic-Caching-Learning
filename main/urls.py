from django.urls import path
from main.views import time_view, decorator_time_view, product_list_view

urlpatterns = [
    path('timeview/', time_view, name='time_view'),
    path('decoratortimeview/', decorator_time_view, name='decorator_time_view'),
    path('productlistview/', product_list_view, name='product_list_view'),
]
