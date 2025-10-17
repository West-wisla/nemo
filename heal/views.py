from django.shortcuts import render
from django.http import HttpResponse
from .models import Albs
from .form import uploadform
# Create your views here.
def album_list(request):
    get_all_album = Albs.objects.all()
    context = {}
    context["get_all_album"] = get_all_album
    return render(request, "album_list.html", context)

def upload(request):
    if request.POST:
       form = uploadform(request.POST)
       print(request.POST)
       if form.is_valid():
           form.save()j
       

    return render(request,'form.html',{'form': uploadform})