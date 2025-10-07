from django.urls import path, include
from rest_framework import routers
from libreria_app import views

from libreria_app import views
#router = routers.DefaultRouter() # este elemento enrutador permite manejar múltiples rutas.
# esta es la base del conjunto de rutas o la raíz de las rutas
# acá se manejan las rutas o ENDsPOINTS que pueda tener tu API router.register(r'programmers', views.ProgrammerViewSet)
# la r permite que no se interprete como un salto de línea o como un escape de carácter
# usamos la r para indicar que no tome los caracteres como \n o \t que es un salto de línea o una tabulación, es un formato tipo RAW de python. 
# 'programmers' es un ENDPOINT
# urlpatterns = [
#  path('', include(router.urls))
# la ruta base va a incluir todos los elementos que tenga el router que hemos creado en URLS
# esta es la lista de URLS que maneja ROUTER en sus elementos URLS 
# ] 






router = routers.DefaultRouter()

router.register(r'nacionalidad', views.Nacionalidad_ViewSet)
router.register(r'autor', views.Autor_ViewSet)
router.register(r'comuna', views.Comuna_ViewSet)
router.register(r'direccion', views.Direccion_ViewSet)
router.register(r'biblioteca', views.Biblioteca_ViewSet)
router.register(r'lector', views.Lector_ViewSet)
router.register(r'tipo_categoria', views.TipoCategoria_ViewSet)
router.register(r'categoria', views.Categoria_ViewSet)
router.register(r'libro', views.Libro_ViewSet)
router.register(r'comunas', views.Prestamo_ViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('libreria_app/listado_nacionalidades',
         views.NacionalidadListView.as_view(), name='biblioteca')
]


