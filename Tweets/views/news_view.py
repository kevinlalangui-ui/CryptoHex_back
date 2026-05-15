import requests
from django.conf import settings
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

NEWSAPI_URL = "https://newsapi.org/v2/everything"


class NewsView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        params = {
            "q": "cryptocurrency OR bitcoin OR ethereum",
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 5,
            "apiKey": settings.NEWS_API_KEY,
        }

        try:
            response = requests.get(NEWSAPI_URL, params=params, timeout=8)
            response.raise_for_status()
            data = response.json()

            noticias = []
            for item in data.get("articles", []):
                noticias.append({
                    "id": hash(item.get("url", "")),
                    "titulo": item.get("title"),
                    "url": item.get("url"),
                    "fuente": item.get("source", {}).get("name", ""),
                    "fecha": item.get("publishedAt"),
                    "monedas": [],
                    "sentimiento": None,
                })

            return Response(noticias, status=status.HTTP_200_OK)

        except requests.exceptions.Timeout:
            return Response(
                {"error": "Timeout al conectar con NewsAPI"},
                status=status.HTTP_504_GATEWAY_TIMEOUT,
            )
        except requests.exceptions.RequestException as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_502_BAD_GATEWAY,
            )