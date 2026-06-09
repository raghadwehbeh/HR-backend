from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from accounts.permissions import IsSuperAdmin
from .models import Service
from .serializers import ServiceSerializer


class ServiceListCreateView(generics.ListCreateAPIView):
    serializer_class = ServiceSerializer
    parser_classes   = [MultiPartParser, FormParser, JSONParser]

    def get_permissions(self):
        if self.request.method == 'GET':
            return []  # public
        return [IsAuthenticated()]

    def get_queryset(self):
        return Service.objects.filter(is_active=True).order_by('order', '-created_at')

    def get_serializer_context(self):
        return {'request': self.request}


class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset           = Service.objects.all()
    serializer_class   = ServiceSerializer
    permission_classes = [IsAuthenticated]
    parser_classes     = [MultiPartParser, FormParser, JSONParser]
    http_method_names  = ['get', 'put', 'delete']

    def get_serializer_context(self):
        return {'request': self.request}


class ServiceReorderView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            service = Service.objects.get(pk=pk)
        except Service.DoesNotExist:
            return Response({'detail': 'غير موجود'}, status=status.HTTP_404_NOT_FOUND)

        new_order = request.data.get('order')
        if new_order is None:
            return Response({'detail': 'حقل order مطلوب'}, status=status.HTTP_400_BAD_REQUEST)

        service.order = new_order
        service.save(update_fields=['order'])
        return Response({'id': service.id, 'order': service.order})