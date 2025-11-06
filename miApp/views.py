from django.shortcuts import render, redirect
from .models import Tarea
from .forms import TareaForm

def home(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TareaForm()
        
    tareas = Tarea.objects.all().order_by('-fecha_creacion')

    context = {
        'tareas': tareas,
        'form': form,
    }
    
    return render(request, "home.html", context)