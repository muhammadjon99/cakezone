from django.shortcuts import render,redirect

from .forms import ContactForm
from .models import *
# Create your views here.



def index(request):
    home = Home.objects.all()
    haqida = About.objects.all()
    mahsulot = Product.objects.all()
    category = Category.objects.get(name = 'wedding')
    category1 = Category.objects.get(name = 'birthday')
    category2 = Category.objects.get(name = 'custom')
    wedding = Product.objects.filter(category = category)
    birthday = Product.objects.filter(category = category1)
    custom = Product.objects.filter(category = category2)
    ishchi = Ishchi.objects.all()
    ishchi1 = Ishchi.objects.order_by('start_year').first()
    contact = Contact.objects.all()
    context = {
        'home': home,
        'haqida': haqida,
        'mahsulot': mahsulot,
        'ishchi': ishchi,
        'contact': contact,
        'wedding': wedding,
        'birthday': birthday,
        'custom': custom,
        "contact_soni": len(Contact.objects.all()),
        "ishchi_soni": len(Ishchi.objects.all()),
        "product_soni": len(Product.objects.all()),
        'ishchi1': ishchi1,
    }
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')
def menu(request):
    return render(request, 'menu.html')
def service(request):
    return render(request, 'service.html')
def team(request):
    return render(request, 'team.html')
def testimonial(request):
    return render(request, 'testimional.html')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})

