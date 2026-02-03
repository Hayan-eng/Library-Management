
from django import forms
from .models import Books,Category


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }

class Bookform(forms.ModelForm):
    class Meta:
        model = Books
        fields = [
            'title',
            'author',
            'photo_books',
            'photo_author',
            'pages',
            'price',
            'retal_day',
            'piroud',
            'total_rental',
            'status',
            'category',
          ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'photo_books': forms.FileInput(attrs={'class': 'form-control'}),
            'photo_author': forms.FileInput(attrs={'class': 'form-control'}),
            'pages': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'retal_day': forms.NumberInput(attrs={'class': 'form-control','id':'rentalprice' }),
            'piroud': forms.NumberInput(attrs={'class': 'form-control','id':'rentaldays'}),
            'total_rental': forms.NumberInput(attrs={'class': 'form-control','id':'rentaltotal'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
        }












