from django.urls import path
from django.contrib.auth.views import LogoutView 
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name ='home'),
    # Auth
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='todo:login'), name='logout'),
    path('register/', views.RegisterPage.as_view(), name='register'),

    # API
    path('api/tasks/', views.TaskListCreateAPIView.as_view()),
    path('api/tasks/<int:pk>/', views.TaskDetailAPIView.as_view()),
    path('api/tasks/<int:pk>/toggle/', views.TaskToggleAPIView.as_view()),

    
]