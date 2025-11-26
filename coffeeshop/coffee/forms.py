from django import forms
from .models import contact_us,hot_coffee,Order
from django.contrib.auth.models import User

from django.contrib.auth.forms import UserCreationForm
from django import forms

class ContactUsForm(forms.ModelForm):
        class Meta:
            model = contact_us
            fields = ['name', 'email', 'message']
            widgets = {
                'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Name'}), 
                'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
                'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Message'}),
            }

from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'date', 'time', 'number_of_people']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }


# class BookingForm(forms.ModelForm):
#     class Meta:
#         model = Booking
#         fields = ['name', 'email', 'phone', 'date', 'time', 'number_of_people']

class LoginForm(forms.Form):
    username = forms.CharField(max_length=63)
    password = forms.CharField(widget=forms.PasswordInput)



# from .models import hot_coffee, Order

# class CoffeeForm(forms.ModelForm):
#     class Meta:
#         model = hot_coffee
#         fields = ['name', 'price', 'rating', 'ch_image']

# class OrderForm(forms.ModelForm):
#     class Meta:
#         model = Order
#         fields = ['quantity']




# class SignUpForm(UserCreationForm):
# 	email = forms.EmailField(label="", widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Email Address'}))
# 	first_name = forms.CharField(label="", max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'First Name'}))
# 	last_name = forms.CharField(label="", max_length=100, widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Last Name'}))

# 	class Meta:
# 		model = User
# 		fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')

# 	def __init__(self, *args, **kwargs):
# 		super(SignUpForm, self).__init__(*args, **kwargs)

# 		self.fields['username'].widget.attrs['class'] = 'form-control'
# 		self.fields['username'].widget.attrs['placeholder'] = 'User Name'
# 		self.fields['username'].label = ''
# 		self.fields['username'].help_text = '<span class="form-text text-muted"><small>Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.</small></span>'

# 		self.fields['password1'].widget.attrs['class'] = 'form-control'
# 		self.fields['password1'].widget.attrs['placeholder'] = 'Password'
# 		self.fields['password1'].label = ''
# 		self.fields['password1'].help_text = '<ul class="form-text text-muted small"><li>Your password can\'t be too similar to your other personal information.</li><li>Your password must contain at least 8 characters.</li><li>Your password can\'t be a commonly used password.</li><li>Your password can\'t be entirely numeric.</li></ul>'

# 		self.fields['password2'].widget.attrs['class'] = 'form-control'
# 		self.fields['password2'].widget.attrs['placeholder'] = 'Confirm Password'
# 		self.fields['password2'].label = ''
# 		self.fields['password2'].help_text = '<span class="form-text text-muted"><small>Enter the same password as before, for verification.</small></span>'