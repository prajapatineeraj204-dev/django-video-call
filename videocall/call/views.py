from django.shortcuts import render

def index(request):
    return render(request, 'call/index.html')

def room(request, room_id):
    return render(request, 'call/room.html', {
        'room_id': room_id
    })
