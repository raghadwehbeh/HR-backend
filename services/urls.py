from django.urls import path
from . import views

urlpatterns = [
    path('',          views.ServiceListCreateView.as_view()),
    path('<int:pk>/', views.ServiceDetailView.as_view()),
    path('<int:pk>/reorder/', views.ServiceReorderView.as_view()),
]