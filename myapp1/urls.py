from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("players/", views.player_list, name="player_list"),
    path("players/update/", views.update_player_list, name="update_player_list"),
    path("players/delete/", views.delete_player_list, name="delete_player_list"),
    path("add_player/", views.add_player, name="add_player"),
    path("player/<int:player_id>/", views.player_detail, name="player_detail"),
    path("update_player/<int:player_id>/", views.update_player, name="update_player"),
    path("delete_player/<int:player_id>/", views.delete_player, name="delete_player"),
]
