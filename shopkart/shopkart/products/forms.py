from django import forms
from .models import Review

class FilterForm(forms.Form):
    q = forms.CharField(required=False)
    category = forms.SlugField(required=False)
    min_price = forms.DecimalField(required=False, min_value=0)
    max_price = forms.DecimalField(required=False, min_value=0)
    sort = forms.CharField(required=False)

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["stars", "comment"]
