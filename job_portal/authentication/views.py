from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth import authenticate,login,logout
from authentication.forms import *
from django.views.generic import TemplateView


# Create your views here.

class SignUpView(View):
    def get(self,request):
        data=UserRegForm()
        return render(request,'registration.html',{'form':data})
    def post(self,request):
        form_data=UserRegForm(data=request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('login')
        return render(request,'registration.html',{'form':form_data})

class LoginView(View):
    def get(Self,request):
        forms=LoginForm()
        return render(request,'login.html',{'form':forms})
    def post(self,request):
        data_form=LoginForm(data=request.POST)
        if data_form.is_valid():
            username=data_form.cleaned_data.get('username')
            password=data_form.cleaned_data.get('password')
            user=authenticate(request,username=username,password=password)
            if user:
                login(request,user)
                return redirect('dashboard')
            else:
                return redirect('login')
        return render(request,'login.html',{'form':data_form})
class LogOutView(View):
    def get(self,request):
        logout(request)
        return redirect("dashboard")
         

    
    