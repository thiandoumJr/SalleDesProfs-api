from rest_framework import serializers
from .models import Professor, Address, Cours, Classe ,Ecole


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ('region', 'ville', 'quartier')
        
        
class ClasseSerializer(serializers.ModelSerializer):
    concernee = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        model = Classe
        fields = '__all__'
        
        
class CoursSerializer(serializers.ModelSerializer):
    concernee = ClasseSerializer(many=True, read_only=True)

    class Meta:
        model = Cours
        fields = ['id','nom', 'mensualite', 'visibilite', 'champsToutLesEnfants', 'plan', 'professor', 'concernee']


class EcoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ecole
        fields = ('id', 'nom', 'aliases')

class ProfessorSerializer(serializers.ModelSerializer):
    address = AddressSerializer(required=False, allow_null=True)
    cours = CoursSerializer(many=True, read_only=True)
    ecoles = EcoleSerializer(many=True, read_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Professor
        fields = ('id', 'first_name', 'last_name', 'email', 'username', 'address', 'cours', 'ecoles', 'password','parcours','is_available')

    def create(self, validated_data):
        address_data = validated_data.pop('address', None)
        if address_data:
            address = Address.objects.create(**address_data)
        else:
            address = None
        password = validated_data.pop('password')
        professor = Professor.objects.create(address=address, **validated_data)
        professor.set_password(password)
        professor.save()
        return professor

    def update(self, instance, validated_data):
        address_data = validated_data.pop('address', {})
        if address_data:
            address_serializer = AddressSerializer(instance=instance.address, data=address_data, partial=True)
            if address_serializer.is_valid():
                address_serializer.save()
        instance = super().update(instance, validated_data)
        password = validated_data.get('password')
        if password:
            instance.set_password(password)
            instance.save()
        return instance

        

# class ProfessorSerializer(serializers.ModelSerializer):
#     address = AddressSerializer()
#     password = serializers.CharField(write_only=True)

#     class Meta:
#         model = Professor
#         fields = ('id', 'first_name', 'last_name', 'email', 'username', 'address', 'password')

#     def create(self, validated_data):
#         address_data = validated_data.pop('address')
#         address = Address.objects.create(**address_data)
#         password = validated_data.pop('password')
#         professor = Professor.objects.create(address=address, **validated_data)
#         professor.set_password(password)
#         professor.save()
#         return professor

     
# class CoursSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Cours
#         fields = ['id', 'mensualite', 'visibilite', 'champsToutLesEnfants', 'plan', 'professor']
        

# class EcoleSerializer(serializers.ModelSerializer):
#     enseigner = serializers.ListField(child=serializers.IntegerField(), write_only=True)

#     class Meta:
#         model = Ecole
#         fields = ('id', 'nom', 'aliases', 'enseigner')

#     def create(self, validated_data):
#         enseignants_data = validated_data.pop('enseigner')
#         ecole = Ecole.objects.create(**validated_data)
#         for enseignant_id in enseignants_data:
#             ecole.enseigner.add(enseignant_id)
#         return ecole

#     def to_representation(self, instance):
#         self.fields['enseigner'] = ProfessorSerializer(many=True, read_only=True)
#         return super().to_representation(instance)
