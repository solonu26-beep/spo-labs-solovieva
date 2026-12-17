from django.shortcuts import render
from .models import Worker

def index_page(request):
    all_workers = Worker.objects.all()
    for worker in all_workers:
        print(worker.id, worker.name, worker.surname, worker.salary)
    return render(request, 'index.html')
