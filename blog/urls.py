from django.urls import path
from .views import TaskAPIView, TaskDetailAPIView

urlspatterns = [
    path('task/', TaskAPIView.as_view()),
    path('task/<int:id>/', TaskDetailAPIView.as_view()),

]