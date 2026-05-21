from django import forms 
from .models import Post 
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
  
  
class PostForm(forms.ModelForm): 
    class Meta: 
        model = Post 
        fields = ['content'] 
        widgets = { 
            'content': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Ce ai în minte?'}), 
        }

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required= True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')