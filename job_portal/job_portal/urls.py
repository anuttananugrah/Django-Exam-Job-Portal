"""
URL configuration for job_portal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from authentication.views import *
from job.views import *
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path("singnup",SignUpView.as_view(),name="reg"),
    path("login",LoginView.as_view(),name="log"),
    path("logout",LogOutView.as_view(),name="logout"),
    path("",JobListView.as_view(),name="dashboard"),
    path("jobdata",JobDataView.as_view(),name="jobdata"),
    path("edit_delete",Update_EditView.as_view(),name="update_edit"),
    path("update/<int:id>",JobUpdateView.as_view(),name="jobupdate"),
    path("delete/<int:id>",JobDeleteView.as_view(),name="jobdelete"),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
