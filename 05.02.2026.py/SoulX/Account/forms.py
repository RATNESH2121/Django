from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

class SignupForms(forms.ModelForm): #model form actualu write on   db ..
    password = forms.CharField(widget=forms.PasswordInput)  #only hide th paswrod ****

    class Meta:
        model = User  #from model inbuilt of meta we are using this 
        fields=['username','email','password']   #auto take input frmo form


class LoginForm(forms.Form):
    username=forms.CharField()
    password =forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data=super().clean()
        username=cleaned_data.get("username")
        password=cleaned_data.get("password")

        self.user = authenticate(username=username,password=password)
        if not self.user:
            raise forms.ValidationError("Invalid username or password")
        
        return cleaned_data
    


