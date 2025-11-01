from rest_framework import generics
from apps.users.models.device import AppVersion
from apps.users.serializers.version import AppVersionCreateSerializer

class VersionCreateApiView(generics.CreateAPIView):
    queryset = AppVersion
    serializer_class = AppVersionCreateSerializer