from django.contrib import admin
from app.models import Task
@admin.register(Task)
class AuthorAdmin(admin.ModelAdmin):
    pass


