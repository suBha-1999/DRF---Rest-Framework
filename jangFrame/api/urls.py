from django.urls import path, include
from . import views

urlpatterns=[
#    path('students/', views.studentView, name = 'students'),
    path('teatypes/', views.TeaAPI, name = 'teatypes'),
    path('teatypes/<int:pk>/', views.TeaAPIid),



    # this section belongs to Employee
    path('employees/', views.Employee.as_view())
    
]