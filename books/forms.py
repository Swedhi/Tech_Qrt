from django import forms

from .models import Book


class BookForm(forms.ModelForm):
    published_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = Book
        fields = ["title", "author", "isbn", "published_date"]
