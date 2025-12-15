from django import forms


class RegisterForm(forms.Form):
    full_name = forms.CharField(max_length=15,min_length=5,widget=forms.TextInput(attrs={
        'placeholder' : "نام و نام خانوادگی خود را وارد کنید",
        'name' : "fullname"
    }))
    email = forms.EmailField(max_length=50,min_length=5,widget=forms.EmailInput(attrs={
        'placeholder' :"example@domain.com",
        'class' :"error-message"
    }))

    phone = forms.CharField(max_length=15,min_length=5,widget=forms.NumberInput(attrs={
    'placeholder' : "09xxxxxxxxx",
    'class' :"error-message"
    }))
    password = forms.CharField(max_length=15,min_length=5,widget=forms.PasswordInput(attrs={
        'placeholder':"رمز عبور قوی انتخاب کنید",
        'class' :"error-message",
        'name':"password"
    }))

    re_password = forms.CharField(max_length=15,min_length=5,widget=forms.PasswordInput(attrs={
        'id' : "confirm-password",
        'placeholder' : "رمز عبور را مجدداً وارد کنید"
    }))

    # edu = forms.ChoiceField(max_length=15,min_length=5,widget=forms.TextInput(attrs={
    #     'id' : "education"
    #
    # }))

    birst = forms.CharField(max_length=15,min_length=6,widget=forms.DateInput(attrs={
        'id' : "birthdate",
        'name' : "birthdate",
        'class':"error-message"
    }))

class LoginForm(forms.Form):
    email = forms.EmailField(max_length=50,min_length=5,widget=forms.EmailInput(attrs={
        'placeholder': "example@domain.com",
        'class': "error-message"
    }))

    password = forms.CharField(max_length=15,min_length=5,widget=forms.PasswordInput(attrs={
        'placeholder': "رمز عبور قوی انتخاب کنید",
        'class': "error-message",
        'name': "password"
    }))