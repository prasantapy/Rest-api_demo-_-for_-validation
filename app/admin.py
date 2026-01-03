from django.contrib import admin
from app.models import Staff

@admin.register(Staff)

class Admin_model(admin.ModelAdmin):
    list_display = ['Name','Email','Age','Sal']
