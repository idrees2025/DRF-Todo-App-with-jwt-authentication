from django.contrib import admin
from app.models import Todo
# Register your models here.

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    model = Todo
    list_display=['id','created_at','user','name','title','des']