from django.shortcuts import render, redirect
from .models import User_login_info, Dish, Category
from .forms import Logform, Dishform, Categoryform


def form_view(request):
    form = Logform()
    if request.method == 'POST':
        form = Logform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # ← Redirect to the same page
    context = {"form": form}
    return render(request, "login.html", context)


def create_dish(request):
    # 1. Check if the user clicked the submit button
    if request.method == 'POST':
        form = Dishform(request.POST)
        
        # 2. Check if the input data is valid and safe
        if form.is_valid():
            form.save()
            return redirect('menu')  # Change 'dish_list' to your success page URL name
            
    # 3. If they are just looking at the page, show a blank form
    else:
        form = Dishform()
        
    return render(request, 'create_dish.html', {'form': form})


def create_category(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        form = Categoryform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('newdish')
    else:
        form = Categoryform()

    return render(request, "create_category.html", {
        "categories": categories,
        "form": form
    })


def about(request):
    context = {"name": 'Little Lemon',
               "Email": 'littlelemon@gmail.com',
               "Phone": "04-78-98-41-20",
               "Aboutus": "Welcome to Little Lemon, where great food and good company come together. We’re a family-owned spot built on a love for fresh ingredients, bold flavors, and honest cooking. Whether you’re stopping by for a quick lunch, a cozy dinner, or celebrating something special, we’re here to make you feel at home. Every dish we serve is made with care — just the way we’d make it for our own family. Thank you for being part of our story. Come as a guest, leave as a friend."
               }
    return render(request, "about.html", context=context)


def home(request):
    return render(request, "home.html")


def members(request):
    users  = User_login_info.objects.all()
    if request.method == 'GET':
        return render(request, "members.html", context={"users": users})


def menu(request):
    items = Dish.objects.all()
    if request.method == 'GET':
        return render(request, "menu.html", context={'items':items})


def display_dish(request, pk=None):
    if pk:
        dish_id = pk
    else:
        dish_id = ""
    if request.method == 'GET':
        item = Dish.objects.get(pk=dish_id)
        return render(request, 'one_dish.html', {'item': item})






