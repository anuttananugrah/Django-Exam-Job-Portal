from django import forms
from job.models import *
class DetailForm(forms.ModelForm):
    class Meta:
        model=JobsModels
        fields=["job_title","Company","place","image"]
        widgets={
            "job_title":forms.TextInput(attrs={"paceholder":"Job Title","class":"form_control"}),
            "company":forms.TextInput(attrs={"paceholder":"Description ","class":"form_control"}),
            "email":forms.EmailInput(attrs={"paceholder":"Email","class":"form_control"}),
            "place":forms.TextInput(attrs={"paceholder":"Phone number","class":"form_control"}),
        }
