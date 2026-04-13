from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .serializers import CarSerializer, BrandSerializer, CarAdminSerializer, BrandAdminSerializer
from .models import Brand, Car

class BrandListCreateAPIView(ListCreateAPIView):
    # queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    lookup_url_kwarg = 'brand_id'
    lookup_field = 'pk'

    def get_queryset(self):
        return Brand.objects.all()  

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return BrandAdminSerializer
        else:
            return BrandSerializer 
        
    

class BrandReteieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    lookup_url_kwarg = 'brand_id'
    lookup_field = 'pk'


    def get_serializer_class(self):
        if self.request.user.is_staff:
            return BrandAdminSerializer
        else:
            return BrandSerializer 
        
    def get_object(self):
        brand = self.queryset.get(pk=self.kwargs.get('brand_id'))
        return brand
    

class CarListCreateAPIView(ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    lookup_url_kwarg = 'car_id'
    lookup_field = 'pk'


    def get_serializer_class(self):
        if self.request.user.is_staff:
            return CarAdminSerializer
        else:
            return CarSerializer 

class CarReteieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    lookup_url_kwarg = 'car_id'
    lookup_field = 'pk'


    def get_serializer_class(self):
        if self.request.user.is_staff:
            return CarAdminSerializer
        else:
            return CarSerializer 
        
    def get_object(self):
        brand = self.queryset.get(pk=self.kwargs.get('car_id'))
        return brand

