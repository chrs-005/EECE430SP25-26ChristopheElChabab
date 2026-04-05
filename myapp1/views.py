from django.shortcuts import get_object_or_404, redirect, render

from .forms import VolleyPlayerForm
from .models import VolleyPlayer


def index(request):
    return render(request, "index.html")


def player_list(request):
    players = VolleyPlayer.objects.all()
    return render(request, "player_list.html", {"players": players})


def update_player_list(request):
    players = VolleyPlayer.objects.all()
    return render(request, "update_player_list.html", {"players": players})


def delete_player_list(request):
    players = VolleyPlayer.objects.all()
    return render(request, "delete_player_list.html", {"players": players})


def add_player(request):
    if request.method == "POST":
        form = VolleyPlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = VolleyPlayerForm()

    players = VolleyPlayer.objects.all()
    return render(
        request,
        "add_player.html",
        {"form": form, "players": players},
    )


def player_detail(request, player_id):
    player = get_object_or_404(VolleyPlayer, pk=player_id)
    return render(request, "player_detail.html", {"player": player})


def update_player(request, player_id):
    player = get_object_or_404(VolleyPlayer, pk=player_id)
    if request.method == "POST":
        form = VolleyPlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return redirect("update_player_list")
    else:
        form = VolleyPlayerForm(instance=player)

    return render(
        request,
        "update_player.html",
        {"form": form, "player": player},
    )


def delete_player(request, player_id):
    player = get_object_or_404(VolleyPlayer, pk=player_id)
    if request.method == "POST":
        player.delete()
        return redirect("delete_player_list")

    return render(
        request,
        "delete_player.html",
        {"player": player},
    )
