from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','content','status','category','published_date']

# class ContactFrom(forms.Form):
#     name = forms.IntegerField()
#     message = forms.CharField(widget=forms.Textarea) 
