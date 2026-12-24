from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from Authentication.permission import IsPhotoOwnerOrAdmin
from summarizer.models import Photo
from summarizer.serializers import PhotoSerializer

class PhotoViewSet(ModelViewSet):
    queryset = Photo.objects.select_related("owner").all()
    serializer_class = PhotoSerializer
    permission_classes = [IsAuthenticated, IsPhotoOwnerOrAdmin]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.query_params.get('q', '')
        if q:
            queryset = queryset.filter(title__icontains=q)
            return queryset