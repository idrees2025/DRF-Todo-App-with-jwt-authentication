from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from app import views

urlpatterns = [
    path('register/',views.RegisterView.as_view()),
    path('login/',views.LoginView.as_view()),
    path('refresh/',TokenRefreshView.as_view()),
    path('list/',views.TodoListView.as_view()),
    path('get/<int:pk>/',views.TodoGetView.as_view())
]