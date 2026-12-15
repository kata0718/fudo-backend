from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import InfoRestaurante, CategoriaMenu, Plato
from .serializers import (
    InfoRestauranteSerializer, CategoriaMenuSerializer, PlatoSerializer,
)


class RestauranteView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        info = InfoRestaurante.objects.first()
        if info is None:
            return Response({'detail': 'Sin datos del local'}, status=404)
        data = InfoRestauranteSerializer(info, context={'request': request}).data
        return Response(data)


class CategoriaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CategoriaMenu.objects.filter(activa=True).order_by('orden')
    serializer_class = CategoriaMenuSerializer
    permission_classes = [AllowAny]


class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.select_related('categoria').all()
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]