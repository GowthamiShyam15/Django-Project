from django.contrib import admin
from django.urls import path
from crudApp import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path('read/',views.retrieve_view),
    path('create/', views.create_view),
    path('delete/<id>',views.delete_view),
    path('update/<id>',views.update_view)
]