from django.shortcuts import render, redirect
from .models import Taom, Category
# Create your views here.
from .forms import CtgForm

def index(request):
    ctgs = Category.objects.all().order_by("-id")

    ctx = {
        "ctgs": ctgs
    }
    return render(request, "index.html", ctx)


def add_food(request):
    ctx = {}
    return render(request, "add_food.html", ctx)


def add_ctg(request):

    if request.POST:
        form = CtgForm(request.POST, request.FILES or None)
        if form.is_valid():
            form.save()
            request.session['success'] = "Yangi Categoriya qo'shildi"
        else:
            request.session['error'] = f"Xatolik: {form.errors}"
        return redirect("add-ctg")

    ctx = {
        "ctg": Category,

    }


    success = request.session.get('success', None)
    error = request.session.get('error', None)
    ctx['success'] = success
    ctx['error'] = error

    try: del request.session['success']
    except: ...
    try: del request.session['error']
    except: ...


    return render(request,"add_category.html", ctx)
