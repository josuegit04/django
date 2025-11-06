from django import forms
from .models import Tarea

class TareaForm(forms.ModelForm):
    estado = forms.ChoiceField(choices=Tarea.OPCIONES_PALABRAS, initial='opcion2')

    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'estado']
        #widgets = {
            #'descripcion': forms.Textarea(attrs={'rows': 4}),}