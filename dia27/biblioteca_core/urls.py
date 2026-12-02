"""
URL configuration for biblioteca_core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path
from catalogo import views 

urlpatterns = [
    path('admin/', admin.site.urls),

    path('catalogo/', views.vista_catalogo, name='catalogo'),
    path('libro/nuevo/', views.vista_crear_libro),
    path('libro/<str:id_libro>/', views.vista_detalle, name='detalle'),

    path('libro/<int:id_libro>/editar/', views.vista_editar_libro),
    path('libro/<int:id_libro>/borrar/', views.vista_borrar_libro),
]
