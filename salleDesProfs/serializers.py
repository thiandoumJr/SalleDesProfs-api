from rest_framework import serializers
from .models import Professor, Address, Cours


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ('region', 'ville', 'quartier')

class ProfessorSerializer(serializers.ModelSerializer):
    address = AddressSerializer()
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Professor
        fields = ('id', 'first_name', 'last_name', 'email', 'username', 'address', 'password')

    def create(self, validated_data):
        address_data = validated_data.pop('address')
        address = Address.objects.create(**address_data)
        password = validated_data.pop('password')
        professor = Professor.objects.create(address=address, **validated_data)
        professor.set_password(password)
        professor.save()
        return professor
    
class CoursSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cours
        fields = ['id', 'mensualite', 'visibilite', 'champsToutLesEnfants', 'plan', 'professor']