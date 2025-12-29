from django.contrib import admin
from .models import Question, Choice

# This creates a visually nice interface to add choices directly inside the Question page
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]

admin.site.register(Question, QuestionAdmin)