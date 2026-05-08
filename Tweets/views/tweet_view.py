from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from Tweets.serializers import TweetSerializer

class TweetView(APIView):
    permission_classes = [AllowAny]#cualquiera pueda entrar


    def post(self, request):
        # contenido ,token,op(tag 1,tag2,tag3)
        print(request.data)
        serializer = TweetSerializer(data=request.data)
        if serializer.is_valid():
            try:
                user = serializer.save()
                print(user)
                return Response({"success": True}, status=status.HTTP_201_CREATED)
            except BaseException as e:
                print(e)
                return Response({"success": False}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


