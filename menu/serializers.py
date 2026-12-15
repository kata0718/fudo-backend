from rest_framework import serializers
from .models import InfoRestaurante, CategoriaMenu, Plato


class InfoRestauranteSerializer(serializers.ModelSerializer):
    class Meta:
        model = InfoRestaurante
        fields = '__all__'


class CategoriaMenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaMenu
        fields = '__all__'


class PlatoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')

    class Meta:
        model = Plato
        fields = '__all__'

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError('El precio debe ser mayor a cero')
        return value

    def validate_codigo(self, value):
        if value.endswith('-TST'):
            raise serializers.ValidationError('Codigo reservado para pruebas internas')
        return value