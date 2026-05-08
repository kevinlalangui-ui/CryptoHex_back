from django.urls import path
from Tweets.views import TweetView

urlpatterns = [
    path('custom-tweet/', TweetView.as_view()),
]