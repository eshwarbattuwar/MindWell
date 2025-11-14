from django.contrib import admin
from .models import Question, AssessmentResponse, AssessmentResult, SupportResource


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'category', 'order', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['text']
    ordering = ['order', 'id']


@admin.register(AssessmentResponse)
class AssessmentResponseAdmin(admin.ModelAdmin):
    list_display = ['question', 'score', 'session_id', 'created_at']
    list_filter = ['question__category', 'score', 'created_at']
    search_fields = ['session_id', 'question__text']


@admin.register(AssessmentResult)
class AssessmentResultAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'overall_score', 'severity', 'created_at']
    list_filter = ['severity', 'created_at']
    search_fields = ['session_id']
    readonly_fields = ['created_at']


@admin.register(SupportResource)
class SupportResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'priority', 'available_24_7', 'is_active', 'created_at']
    list_filter = ['resource_type', 'available_24_7', 'is_active', 'created_at']
    search_fields = ['title', 'description']
    ordering = ['-priority', 'title']
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'resource_type', 'priority', 'is_active')
        }),
        ('Contact Information', {
            'fields': ('url', 'phone', 'text_number', 'available_24_7')
        }),
        ('Targeting', {
            'fields': ('applicable_categories',),
            'description': 'Comma-separated categories (e.g., anxiety, depression, stress, self_esteem, social)'
        }),
    )
