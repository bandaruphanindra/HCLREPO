from django.urls import path
from . import views
from django.conf.urls.static import static

urlpatterns = [
    path('page1/',views.secondpage, name = 'secondpage'),
    path('page2/',views.thirdpage, name = 'thirdpage'),
    path('photo/',views.photo, name = 'photo'),
    path('login/',views.login),
    path('date/',views.function8),
   ]