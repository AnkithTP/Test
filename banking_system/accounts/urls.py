from django.urls import path
from . import views
urlpatterns=[
    path('create-account/',views.create_account,name='create_account'),
    path('view-balance/<int:id>/',views.view_balance,name='view_balance'),
    path('deposit/<int:id>/',views.deposit_money,name='deposit_money'),

]

