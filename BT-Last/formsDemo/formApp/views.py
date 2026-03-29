from django.shortcuts import render
from . import forms

# Create your views here.
def empDetails(request):
    form = forms.Employee_Info()
    empInfo = {"form1":form}
    return render(request,"formApp/forms.html",context=empInfo)

