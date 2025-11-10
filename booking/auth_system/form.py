from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from auth_system.models import User


class LoginForm(AuthenticationForm):
    class Meta:
        model = User
        fields = '__all__'
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs
            
            for field in self.fields.values()):
                field.widget.attrs.update({'class': 'form-control mb-3'})
                
class registerForm(userCreationForm):
    class Meta:
        model = User
        fields = '__all__'
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs
            
            for field in self.fields.values()):
                field.widget.attrs.update({'class': 'form-control mb-3'})
                



