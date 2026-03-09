from django.shortcuts import render,redirect
from django.views import View
from job.forms import DetailForm
from job.models import *
from django.views.generic import CreateView,TemplateView

# Create your views here.

class JobDataView(View):
    def get(self,request):
        data=DetailForm()
        return render(request,'details.html',{'form':data})
    def post(self,request):
        form_data=DetailForm(data=request.POST,files=request.FILES)
        userobj=request.user
        if form_data.is_valid():
            data=form_data.save(commit=False)
            data.user=userobj
            data.save()
            return redirect("dashboard")
    
class JobListView(View):
    def get(self,request):
        data=JobsModels.objects.all()
        return render(request,"dashboard.html",{"form":data})

class JobUpdateView(View):
    def get(self,request,**kwargs):
        gid=kwargs.get("id")
        data=JobsModels.objects.get(id=gid)
        form_data=DetailForm(instance=data)
        return render(request,'updatejob.html',{"form":form_data})
    def post(self,request,**kwargs):
        gid=kwargs.get("id")
        datas=JobsModels.objects.get(id=gid)
        data=DetailForm(data=request.POST,instance=datas)
        if data.is_valid():
            data.save()
            return redirect("dashboard")
        else:
            return render(request,'updatejob.html',{"form":data})
    
class JobDeleteView(View):
    def get(self,request,**kwargs):
        gid=kwargs.get("id")
        data=JobsModels.objects.get(id=gid).delete()
        return redirect("dashboard")

class HomeView(TemplateView):
    template_name="dashboard.html"

class Update_EditView(View):
    def get(self,request):
        data=JobsModels.objects.filter(user=request.user)

        return render(request,'delete_edit.html',{"form":data})