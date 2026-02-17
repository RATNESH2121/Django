from rest_framework import serializers

from .models import NewPerson

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewPerson
        fields = '__all__' #gettiing all thedata from models 
