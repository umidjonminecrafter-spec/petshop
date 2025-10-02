from django.urls import path

from .views import index,booking,contact,about,price,service,single,sikl,detail,PeterCreateView,PeterUpdateView,PeterDeleteView

urlpatterns = [
    path('',index,name='index'),

    path('booking/',booking,name='booking'),
    path('contact/',contact,name='contact'),
    path('about/', about,name='about'),
    path('price/',price,name='price'),
    path('service/',service,name='service'),
    path('single/',single,name='single'),
    path('sikl/',sikl,name='sikl'),
    path('detail/<int:id>/', detail, name='detail'),
    path('pets-create/',PeterCreateView.as_view(),name='pets-create'),
    path('pets-update/<int:pk>/',PeterUpdateView.as_view(),name='pets-update'),
    path('pets-delete/<int:pk>/',PeterDeleteView.as_view(),name='pets-delete'),







]
