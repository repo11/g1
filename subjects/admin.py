from django.contrib import admin
from .models import Subject
@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin): list_display=('name','difficulty','created_at'); search_fields=('name',)
