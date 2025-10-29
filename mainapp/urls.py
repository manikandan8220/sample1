from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),                     
    path('education/', views.education_view, name='education'),  
    path('products/', views.product_dashboard, name='products'), 
    path('ourstory/', views.ourstory, name='ourstory'),
    path('activities/', views.activities, name='activities'),
    path('partytime/', views.partytime, name='partytime'),
    path('gallery/', views.gallery, name='gallery'),
    path('advisor/', views.advisor_view, name='advisor'),
    path('donate/', views.donate_view, name='donate'),
    path('contact/', views.contact_view, name='contact'),

  
]