from django.core.serializers import serialize
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from Tweets.models import Tweets
from Tweets.serializers import TweetSerializer

class TweetView(APIView):
    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]#cualquiera pueda entrar
        return [IsAuthenticated()]

    def get(self,request):
        tweets = Tweets.objects.all()
        serializer = TweetSerializer(tweets, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self, request):
        # contenido ,token,op(tag 1,tag2,tag3)
        print("Usuario:", request.user)
        print("Autenticado:", request.user.is_authenticated)
        print(request.data)

        serializer = TweetSerializer(data=request.data)
        if serializer.is_valid():
            try:
                serializer.save(usuario=request.user)
                return Response({"success": True}, status=status.HTTP_201_CREATED)
            except BaseException as e:
                print(e)
                return Response({"success": False}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UserTweetsView(APIView):
    def get_permissions(self):#porque no clases
        return [IsAuthenticated()]
    def get(self, request):
        tweets = Tweets.objects.filter(usuario=request.user)
        serializer =TweetSerializer(tweets, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
class TweetDetailView(APIView):#co
    def delete(self, request, pk):
        try:
            tweet = Tweets.objects.get(pk=pk, usuario=request.user)
        except Tweets.DoesNotExist:
            return Response({"error": "..."}, status=404)
        tweet.delete()
        return Response({"success": True}, status=204)