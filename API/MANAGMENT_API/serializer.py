from rest_framework import serializers
from. models import CarItems
class CarItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarItems
        fields = '__all__'
        
 