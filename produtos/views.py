from rest_framework import viewsets, mixins
from rest_framework.permissions import AllowAny
from .models import Produto
from .serializers import ProdutoSerializer

class ProdutoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    mixins.CreateModelMixin, 
    viewsets.GenericViewSet
):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer
    permission_classes = [AllowAny]

