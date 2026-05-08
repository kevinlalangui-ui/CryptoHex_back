from django.conf import settings
from rest_framework import serializers
from Tweets.models import Tweets

class TweetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tweets
        fields=(
            "id","contenido","token","tag1","tag2","tag3"
        )

    def validate(self,data):
        for tag in ["tag1","tag2","tag3"]:
            if data.get(tag, None) is None:
                pass
            else:
                if not data.get(tag).isalpha():
                    raise serializers.ValidationError("los tag deben contener solo letras")
