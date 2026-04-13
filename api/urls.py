from django.urls import path

from .views import BrandListCreateAPIView, BrandReteieveUpdateDestroyAPIView, CarListCreateAPIView, CarReteieveUpdateDestroyAPIView


urlpatterns = [
    path('brand/', BrandListCreateAPIView.as_view(), name='brands'),
    path('brand/<int:brand_id>', BrandReteieveUpdateDestroyAPIView.as_view(), name='brand_detail'),
    path('car/', CarListCreateAPIView.as_view(), name='cars'),
    path('car/<int:car_id>', CarReteieveUpdateDestroyAPIView.as_view(), name='car_detail'),
]

