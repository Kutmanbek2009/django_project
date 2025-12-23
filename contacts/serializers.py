from rest_framework import serializers
from .models import Contact

class ContactSerializer(serializers.ModelSerializer):
    name = serializers.CharField(allow_blank=True, max_length=50)
    class Meta:
        model = Contact
        fields = '__all__'


    def validate_name(self, value):
        if value.strip() == "":
            raise serializers.ValidationError("Аты бош болбошу керек")
        return value

    def validate_phone(self, value):
        if len(value) < 9:
            raise serializers.ValidationError('Телефон номер кыска')
        return value