from django.shortcuts import render, get_object_or_404, redirect
from .models import Libro
from .forms import LibroForm

# EL LISTADO (READ múltiple del CRUD)
def vista_catalogo(request):
    # ORM: Toma todos los libros de la base de datos
    todos_los_libros = Libro.objects.all()
    # 'render' une el diccionario de ingredientes Python con el diseño HTML base.
    return render(request, 'catalogo.html', {'libros': todos_los_libros})

# EL DETALLE (READ individual del CRUD)
def vista_detalle(request, id_libro):
    # Si piden el id 99 pero no existe, levanta de golpe una pantalla 404 Not Found automáticamente
    libro_seleccionado = get_object_or_404(Libro, id=id_libro)
    return render(request, 'detalle_libro.html', {'libro': libro_seleccionado})

def vista_crear_libro(request):
    if request.method == "POST":
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save() # ¡PUM! INSERT mágico a la base de datos sin SQL
            return redirect('catalogo')
    else:
        form = LibroForm() # Formulario en blanco esperando
        
    return render(request, 'formulario.html', {'form': form})

def vista_editar_libro(request, id_libro):
    libro_viejo = get_object_or_404(Libro, id=id_libro)
    if request.method == "POST":
        # Metemos los datos nuevos (POST), pero avisando de que sobreescriban a (instance=libro_viejo)
        form = LibroForm(request.POST, instance=libro_viejo)
        if form.is_valid():
            form.save()
            return redirect('detalle', id_libro=libro_viejo.id)
    else:
        form = LibroForm(instance=libro_viejo) # Formulario YA relleno
    return render(request, 'formulario.html', {'form': form})

def vista_borrar_libro(request, id_libro):
    libro = get_object_or_404(Libro, id=id_libro)
    if request.method == "POST":
        libro.delete()
        return redirect('catalogo')
    return render(request, 'confirmar_borrado.html', {'libro': libro})