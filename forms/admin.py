from django.contrib import admin
from .models import ExamForm

@admin.register(ExamForm)
class ExamFormAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'course', 'year', 'user', 'submitted_at')
    search_fields = ('full_name', 'course', 'phone')
    list_filter = ('year', 'submitted_at')

