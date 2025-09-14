from django.urls import path
from accounts import views
from .views import health_check
urlpatterns = [
    
    path('health/', health_check),
    path('login/', views.login_pg, name='login'),
    path('register/', views.register_pg, name='register'),
    path('verify-account/<token>/' , views.verify_email_token ,  name= 'verify_email_token'),
    path('verify-vendor-account/<token>/' , views.verify_email_token_vendor ,  name= 'verify_email_token_vrndor'),
    path('send_otp/<email>/' , views.send_otp, name='send_otp'),
    path('verify-otp/<email>/' , views.verify_otp, name='verify_otp'),
    path('login-vendor/' , views.login_vendor, name='login_vendor'),
    path('register-vendor/' , views.register_vendor, name='register_vendor'),
    path('vendor-dashboard/' , views.dashboard_vendor , name='dashboard_vendor'),
    path('dashboard/' , views.dashboard , name='dashboard'),
    path('add-hotel/' , views.add_hotel , name='add_hotel'),
    path('<slug>upload-images/', views.upload_images, name='upload_images')

]
