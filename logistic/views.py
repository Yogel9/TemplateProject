"""
Вьюхи для приложения `logistic`.

Содержит простой hello-world endpoint для примера.
"""

from rest_framework.views import APIView
from rest_framework.response import Response


class HelloWorldView(APIView):
    """
    Простейший API endpoint для проверки, что проект работает.
    """

    def get(self, request):
        return Response({"message": "hello world"})
