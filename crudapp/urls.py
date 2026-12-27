from django.urls import path
from django.views.generic import RedirectView
from .import views

urlpatterns=[
  path('',RedirectView.as_view(pattern_name='index',permanent=False)), #redirect to index
  path('index/',views.index,name="index"),
  path('index/customer_edit/<int:id>/',views.customer_edit,name="customer_edit"),
  path('index/customer_delete/<int:id>/',views.customer_delete,name="customer_delete"),
]