from django import forms

class Employee_Info(forms.Form):
    name = forms.CharField()
    salary = forms.IntegerField()
    age = forms.IntegerField()
    Addr = forms.CharField()