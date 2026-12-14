from django.urls import path
from . import views

app_name = "api"
urlpatterns = [
    # ex: /
    path("", views.index, name="index"),
    # ex: /array/?find=6000
    path("array/", views.array_view, name="array"),
    # ex: /linked-list/?add=Song D
    path("linked-list/", views.linked_list_view, name="linked-list"),
    # ex: /stack/?undo=2&brackets={[()]}
    path("stack/", views.stack_view, name="stack"),
    # ex: /queue/?join=Bola
    path("queue/", views.queue_view, name="queue"),
    # ex: /heap/
    path("heap/", views.heap_view, name="heap"),
    # ex: /hashmap/?name=Amaka
    path("hashmap/", views.hashmap_view, name="hashmap"),
    # ex: /binary-tree/?find=65
    path("binary-tree/", views.binary_tree_view, name="binary-tree"),
    # ex: /big-o/?n=100000
    path("big-o/", views.big_o_view, name="big-o"),
]
