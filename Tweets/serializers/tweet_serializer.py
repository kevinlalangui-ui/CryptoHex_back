from django.conf import settings
from rest_framework import serializers
from Tweets.models import Tweets

class TweetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tweets
        fields=(
            "id","contenido","token","tag1","tag2","tag3","fecha_creacion"
        )

    def validate(self, data):
        for tag in ["tag1", "tag2", "tag3"]:
            valor = data.get(tag)
            if valor is not None and valor != "":  # ← añade esta condición
                if not valor.isalpha():
                    raise serializers.ValidationError("los tag deben contener solo letras")
        return data