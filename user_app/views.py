from django.shortcuts import render
from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from django.views import View
from .forms import RegisterForm, LoginForm
from django.db.models import Q
from .models import User
# Create your views here.

class Register(View):
    def get(self,request):
        register_form = RegisterForm()
        return render(request,'register-page.html',{
            'register_form':register_form
        })
    def post(self,request):
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            email = register_form.cleaned_data.get('email')
            phone = register_form.cleaned_data.get('phone')
            password = register_form.cleaned_data.get('password')
            re_password = register_form.cleaned_data.get('re_password')
            # edu = register_form.cleaned_data.get('edu')
            birst = register_form.cleaned_data.get('birst')
            if password != re_password:
                register_form.add_error('re_password','رمز عبور مطابقت ندارد')
                return render(request, 'register-page.html', {
                    'register_form': register_form
                })
            user = User.objects.filter(Q(email=email)  |  Q(phone=phone)).first()
            if user is not None:
                register_form.add_error('email','شما قبلا ثبت نام کرده اید')
                return render(request, 'register-page.html', {
                    'register_form': register_form
                })
            else:
                return render(request, 'register-page.html', {
                    'register_form': register_form
                })


class LoginView(View):
    def get(self,request):
        login_form = LoginForm()
        return render(request,'login-page.html',{
            'login_form':login_form
        })
    def post(self,request):
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            email = login_form.cleaned_data.get('email')
            password = login_form.cleaned_data.get('password')
            user = User.objects.filter(email=email).first()
            if user is not None:
                if user.check_password(password):
                    login(request, user)
                    return render(request, 'login-page.html', {
                    'login_form': login_form
                    })
                else:
                    return render(request, 'login-page.html', {
                        'login_form': login_form
                    })
            else:
                return render(request,'login-page.html',{
                'login_form':login_form
        })










