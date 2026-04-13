from rest_framework import serializers

from .models import Car, Brand

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'
        read_only_fields = ('id', )

    def validate_name(self, value):
        
        if not value.istitle():
            raise serializers.ValidationError('Nomi katta harfda bolishi kerak')
        
        return value
        

    def validate_founded_year(self, value):

        if not len(value)>4 and len(value)<5:
            raise serializers.ValidationError("4 xoanli bolishi kerak")
        
        return value
    
    def validate_description(self, value):
        
        if not value.istitle():
            raise serializers.ValidationError('Description katta harfda bolishi kerak')
        
        return value
    
class CarAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ('name', 'year', 'price', 'colour', 'brand')
        read_only_fields = ('id', )

    def validate_name(self, value):
        
        if not value.istitle():
            raise serializers.ValidationError('Nomi katta harfda bolishi kerak')
        
        return value
        

    def validate_founded_year(self, value):

        if not len(value)>4 and len(value)<5:
            raise serializers.ValidationError("4 xoanli bolishi kerak")
        
        return value
    
    def validate_description(self, value):
        
        if not value.istitle():
            raise serializers.ValidationError('Description katta harfda bolishi kerak')
        
        return value

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = '__all__'


    def validate_name(self, value):
        if not value.istitle():
            raise serializers.ValidationError('Nomi katta harfda bolishi kerak')
        
        return value

class BrandAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ('name', 'founded_year')


    def validate_name(self, value):
        if not value.istitle():
            raise serializers.ValidationError('Nomi katta harfda bolishi kerak')
        
        return value
    
    