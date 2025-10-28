from django.urls import path
from .views import BookListCreateAPIView, BookDetailAPIView, RegisterAPIView, LoginAPIView, LogoutAPIView


urlpatterns = [
    path('books/', BookListCreateAPIView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', BookDetailAPIView.as_view(), name='book-detail'),
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),

]

# "token": "a9bcc60cff1db77e2b1df49dd0e2c77b0cca1ab2"