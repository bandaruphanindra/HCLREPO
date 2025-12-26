from django.urls import path
from . import views
from .views import function4

# app_name = 'navbar'
urlpatterns = [
    path('link1/',views.function1, name = 'home'),
    path('',views.function2),
    path('link3/',views.function3, name = 'contact'),
    path('link4/', views.function4, name = 'review'),
    path('link5/',views.register1),
    path('link6/',views.function5, name = 'sdpreview'),
    path('link6/link7/',views.function6),
    path('link8/',views.login1, name = 'login'),
    path('BusinessSystem/',views.businesssystem, name = 'BusinessSystem'),
    path('klu/',views.function7),
    path('conatctus/',views.contactus1, name = 'contactus'),
    path('mail/',views.mail1, name = 'mail'),
    path('db/',views.function8)
]
