from django.shortcuts import render, redirect, get_object_or_404
from .models import Video, Category
from .forms import VideoForm


def home(request):
    category_id = request.GET.get("category")
    videos = Video.objects.select_related("category").all()
    if category_id:
        videos = videos.filter(category_id=category_id)

    categories = Category.objects.all()

    context = {
        "videos": videos,
        "categories": categories,
        "active_category": int(category_id) if category_id else None,
        "total_videos": Video.objects.count(),
    }
    return render(request, "videos/home.html", context)


def add_video(request):
    if request.method == "POST":
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = VideoForm()
    return render(request, "videos/add_video.html", {"form": form, "is_edit": False})


def edit_video(request, pk):
    video = get_object_or_404(Video, pk=pk)
    if request.method == "POST":
        form = VideoForm(request.POST, request.FILES, instance=video)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = VideoForm(instance=video)
    return render(request, "videos/add_video.html", {"form": form, "is_edit": True, "video": video})


def delete_video(request, pk):
    video = get_object_or_404(Video, pk=pk)
    if request.method == "POST":
        video.delete()
        return redirect("home")
    return render(request, "videos/delete_confirm.html", {"video": video})