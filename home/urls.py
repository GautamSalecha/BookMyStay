from django.urls import path
from home import views
from .views import health_check
urlpatterns = [
    path('', views.index, name='index'),  
    path('health/', health_check),


]
