from django.urls import path,include
from userproject import views

urlpatterns = [
 path('login/',views.loginuser,name='login'),
 path('index/',views.index,name='index'),
 path('logout/',views.logoutuser,name='logout'),
]
