
from django.shortcuts import render
from .models import Friend

def home(request):
    query = request.GET.get('q') # সার্চ বক্স থেকে নাম নেওয়া
    if query:
        friends = Friend.objects.filter(name__icontains=query)
    else:
        friends = Friend.objects.all()
    return render(request, 'home.html', {'friends': friends})