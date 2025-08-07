from django.urls import path
from .views import BookListApiView, BookDetailApiView, BookCreateApiView, BookUpdateApiView, BookDeleteApiView

urlpatterns = [
    path('', BookListApiView.as_view()),
    path('books/', BookListApiView.as_view()),
    path('<int:pk>/', BookDetailApiView.as_view()),
    path('<int:pk>/create/', BookCreateApiView.as_view()),
    path('<int:pk>/update/', BookUpdateApiView.as_view()),
    path('<int:pk>/delete/', BookDeleteApiView.as_view()),
]