from django import forms

from .models import Todo


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description", "completed"]
        labels = {
            "title": "Title",
            "description": "Description (optional)",
            "completed": "Completed",
        }
        error_messages = {
            "title": {
                "required": "Title cannot be empty or only spaces.",
                "max_length": "Title must be 150 characters or fewer.",
            },
        }