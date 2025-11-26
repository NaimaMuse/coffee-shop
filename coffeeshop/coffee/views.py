from django.shortcuts import render, get_object_or_404, redirect
from django .http import HttpResponse
from.models import hot_coffee
from.models import iced_coffee,Booking,hot_coffee
from .models import contact_us
from .forms import ContactUsForm
from .forms import BookingForm
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
from .forms import LoginForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required






def home(request):
    return render(request,'index.html')


def about(request):
    return render(request,'aboutus.html')

def service(request):
    return render(request,'service.html')



def icecoffee(request):
    ice_coffees = iced_coffee.objects.all()
    context = {'ice_coffees':ice_coffees}
    return render(request,'icecofee.html',context)

def hotcoffee(request):
    hot_coffee = hot_coffee.objects.all()
    context = {'hot_coffee':hot_coffee}
    return render(request,'hotcofee.html',context)


def contact_us(request):
    if request.method == 'POST':
        form = ContactUsForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'contact_success.html') 
    else:
        form = ContactUsForm()
    return render(request, 'contact_us.html', {'form': form})




def book_table(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your booking was successful!")
            return redirect('booking_success')
    else:
        form = BookingForm()
    
    return render(request, 'book_table.html', {'form': form})

def booking_success(request):
    return render(request, 'booking_success.html')



def login_view(request):
        if request.method ==  "POST":
             username = request.POST['username']
             password = request.POST['password']
             user = authenticate(request,username=username,password=password)
             if user is not None:
                  login(request,user)
                  messages.success(request,("you have been logged in"))
                  return redirect('index')
             else:
                messages.success(request,("there was an error try again"))
                return redirect('login')
             
        else:
            return render(request, 'login.html',{})

def logout_view(request):
        logout(request)
        messages.success(request,("you have been logged out....."))
        return redirect('index')

def register_view(request):
    form = UserCreationForm()
    if request.method =="POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    context = {'form':form}
    return render(request,'register.html',context)


from .models import hot_coffee
from .forms import BookingForm

from django.shortcuts import render, get_object_or_404, redirect
from .models import Booking
from .forms import BookingForm

from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
# from .models import staff

# class stafistView(ListView):
#     model = staff
#     template_name = 'book_list.html'

# class stafDetailView(DetailView):
#     model = staff
#     template_name = 'book_detail.html'

# class satffCreateView(CreateView):
#     model = staff
#     template_name = 'book_form.html'
#     fields = ['name', 'shift']

# class staffUpdateView(UpdateView):
#     model = staff
#     template_name = 'book_form.html'
#     fields = ['title', 'author', 'published_date']

# class staffDeleteView(DeleteView):
#     model = staff
#     template_name = 'book_confirm_delete.html'
#     success_url = reverse_lazy('book-list')


# #