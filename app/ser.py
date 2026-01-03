from rest_framework import serializers
from app.models import Staff

class myserializers(serializers.ModelSerializer):
    class Meta:

        model = Staff
        fields = '__all__'
    
    def validate(self,data):
        if Staff.objects.filter(
            Email=data['Email']
        ).exists():
            raise serializers.ValidationError (
                "Email already exists"
            )
        return data

    def validate_Age(self,value):
        if value < 0:
            raise serializers.ValidationError('Pls greater then 0 age ')