from django.http import HttpResponse
from django.shortcuts import render
from.models import Petshop,Peter
from .forms import EmailForm
from django.views.generic import CreateView,UpdateView,DeleteView
# Create your views here.
def index(request):
    pet = Petshop.objects.all()
    pets = Peter.objects.all()
    if request.method == "POST":
        form = EmailForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse(" ukam email qabul qilindi")
        else:
            return HttpResponse("ukam email qabul qilinmadi")




    return render(request, 'index.html', context={'pet': pet, 'pets': pets})
def about(request):
    pets = Peter.objects.all()
    return render(request,'about.html',context={'pets': pets})
def contact(request):
    return render(request,'contact.html',context={})

def booking(request):
    return render(request,'booking.html',context={})
def price(request):
    return render(request,'price.html',context={})
def service(request):
    return render(request,'service.html',context={})
def single(request):
    return render(request,'single.html',context={})
def sikl(request):
    pet = Petshop.objects.all()
    return render(request,'sikl.html',context={'pet':pet})
def detail(request,id):
    pets=Peter.objects.get(id=id)
    return render(request,'detail.html',context={'object':pets})

class PeterCreateView(CreateView):
    model = Peter
    template_name = "crud/pets_create.html"
    fields = "__all__"
    success_url = "/"
class PeterUpdateView(UpdateView):
    model = Peter
    template_name = "crud/pets_update.html"
    fields = "__all__"
    success_url = "/"
class PeterDeleteView(DeleteView):
    model = Peter
    template_name = "crud/pets_delete.html"
    success_url = "/"

