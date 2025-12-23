"""
URL configuration for api_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

from contacts.models import Contact
from contacts.views import Hello, Kutmanbek, Namazbek, Rayana, Kadyrjan, Aidai, Malika, TestSerializer, ContactCreate, \
    ContactDetail, ContactDelete, ContactUpdate, contact_list, contact_create, contact_delete

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', Hello.as_view()),
    path('kutmanbek/', Kutmanbek.as_view()),
    path('kadyrjan/', Kadyrjan.as_view()),
    path('namazbek/', Namazbek.as_view()),
    path('rayana/', Rayana.as_view()),
    path('aidai/', Aidai.as_view()),
    path('malika/', Malika.as_view()),
    path('test_ser/', TestSerializer.as_view()),
    path('contact/create/', ContactCreate.as_view()),
    path('contacts/<int:pk>/', ContactDetail.as_view()),
    path('contacts/<int:pk>/delete/', ContactDelete.as_view()),
    path('contacts/<int:pk>/update/', ContactUpdate.as_view()),
    path('fbv/contacts/', contact_list),
    path('fbv/contacts/create/', contact_create),
    path('fbv/contact/delete/<int:pk>/', contact_delete),

]



