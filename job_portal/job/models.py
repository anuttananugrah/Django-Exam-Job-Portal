from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class JobsModels(models.Model):
    job_title=models.CharField(max_length=100)
    Company=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    image=models.ImageField(upload_to="resume")
    created_at=models.DateTimeField(auto_now_add=True,null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE)