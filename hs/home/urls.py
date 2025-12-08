from django.urls import path,include
from . import views

urlpatterns = [
    path("",views.home,name='home'),
    path("about/",views.about,name='about'),
    path("booking/",views.booking,name='booking'),
    path("doctors/",views.doctors_view,name='doctors'),
    path("doctors/<int:id>",views.doc_id,name='doctors_id'),
    path("contact/",views.contact,name='contact'),
    path("department/",views.department,name='department'),
    path("register/",views.register_view,name='register'),
    path("login/",views.login_view,name='login'),
]
