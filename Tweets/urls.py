from django.urls import path
from Tweets.views import TweetView, UserTweetsView, NewsView
from Tweets.views.tweet_view import TweetDetailView

urlpatterns = [
    path('custom-tweet/', TweetView.as_view()),
    path('',TweetView.as_view()),
    path('tweets/',TweetView.as_view()),
    path('user-tweets/',UserTweetsView.as_view()),
    path('news/',NewsView.as_view()),
    path('tweets/<int:pk>',TweetDetailView.as_view()),
]