from django import forms
from .models import usdata,con

class usform(forms.ModelForm):
    class Meta:
        model = usdata
        fields = "__all__"

class updateform(forms.ModelForm):
    class Meta:
        model = usdata
        fields = ["firstname","lastname","email","city","state","number"]

class conform(forms.ModelForm):
    class Meta:
        model = con
        fields = "__all__"
