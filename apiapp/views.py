from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAdminUser
from rest_framework_api_key.models import APIKey

class GenerateAPIKeyView(APIView):
    permission_classes = [IsAdminUser]  # Only admins can create API keys

    def post(self, request):
        name = request.data.get("name", "default-key")
        api_key, key = APIKey.objects.create_key(name=name)
        return Response({"api_key": key})
    

from .permissions import IsEditor

class EditorOnlyView(APIView):
    permission_classes = [IsEditor]

    def get(self, request):
        return Response({"message": "Hello, Editor!"})
    

from rest_framework_api_key.permissions import HasAPIKey

class SomeProtectedView(APIView):
    permission_classes = [HasAPIKey]

    def get(self, request):
        return Response({"message": "You used an API key!"})

