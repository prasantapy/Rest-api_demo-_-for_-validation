
from django.contrib import admin
from django.urls import path
from app.views import Myclassview
urlpatterns = [
    path('admin/', admin.site.urls),
    path('staff/',Myclassview.as_view(),name='staff')
]
