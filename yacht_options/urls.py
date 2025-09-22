from django.urls import path
from . import views

urlpatterns = [ 
        #path('', views.index, name='index'),
                path('', views.main_menu, name='menu'),
                path('contact_us', views.contact_us, name='contact_us'),
                path('request_quote', views.request_quote, name='request_quote'),
                path('yacht_menu', views.yacht_menu, name='yacht_menu'),
                path('<int:yacht>', views.yacht_options_by_number, name='yacht_options_by_number'),
                path('<str:yacht>', views.yacht_option, name='yacht_option'),
        ]