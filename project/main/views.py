from django.db.models import Model
from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest
from django.contrib.auth.decorators import login_required

from .models import Category, Elon, Comment, ElonLike
from .forms import ElonForm, CommentForm


def home(request):
    categories = Category.objects.all()
    elons = Elon.objects.all()
    context = {
        'categories': categories,
        'elons': elons,
        'title': "Elonlar"
    }
    return render(request, 'main/index.html', context)


def elon_detail(request, elon_id):
    elon = Elon.objects.get(id=elon_id)
    categories = Category.objects.all()
    comments = Comment.objects.filter(elon=elon).order_by('-created')

    elon.views += 1
    elon.save()

    context = {
        'elon': elon,
        'categories': categories,
        'form': CommentForm(),
        'comments': comments
    }

    return render(request, 'main/detail.html', context)


def elon_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)
    elons = Elon.objects.filter(category=category)

    context = {
        'categories': categories,
        'elons': elons,
        'title': category.name
    }
    return render(request, 'main/index.html', context)


def add_elon(request: HttpRequest):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = ElonForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                elon = form.save()
                return redirect('detail', elon_id=elon.pk)
        else:
            form = ElonForm()
        context = {
            'form': form
        }
        return render(request, 'main/add_elon.html', context)
    else:
        return redirect('home')


def update_elon(request, elon_id: int):
    elon = Elon.objects.get(id=elon_id)

    if request.method == 'POST':
        form = ElonForm(data=request.POST, files=request.FILES, instance=elon)
        if form.is_valid():
            form.save()
            return redirect('detail', elon_id=elon.id)

    form = ElonForm(instance=elon)
    context = {
        'form': form
    }
    return render(request, 'main/add_elon.html', context)


def delete_elon(request, elon_id: int):
    elon = Elon.objects.get(id=elon_id)
    if request.method == 'POST':
        elon.delete()
        return redirect('home')
    context = {
        'elon': elon
    }
    return render(request, 'main/confirm_delete.html', context)


# ----------------------start comment--------------------

@login_required(login_url='home')
def save_comment(request, elon_id: int):
    elon = Elon.objects.get(id=elon_id)
    if request.method == 'POST':
        form = CommentForm(data=request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.elon = elon
            comment.user = request.user
            comment.save()
    return redirect('detail', elon_id=elon.pk)


@login_required(login_url='home')
def update_comment(request, elon_id: int, comment_id: int):
    comment = Comment.objects.get(id=comment_id, elon_id=elon_id)
    context = {}
    if request.user == comment.user:
        if request.method == 'POST':
            form = CommentForm(data=request.POST, instance=comment)
            if form.is_valid():
                form.save()
                return redirect('detail', elon_id=elon_id)
        context['form'] = CommentForm(instance=comment)
    return render(request, 'main/update_comment.html', context)


@login_required(login_url='home')
def delete_comment(request, comment_id: int):
    comment = Comment.objects.get(pk=comment_id)
    if comment.user == request.user or request.user.is_superuser:
        if request.method == 'POST':
            elon_id = comment.elon.pk
            comment.delete()
            return redirect('detail', elon_id=elon_id)
        return render(request, 'main/confirm_delete_comment.html', {'comment': comment})
    else: return redirect('home')

# ----------------------end comment----------------------

@login_required(login_url='home')
def add_like_for_new(request, elon_id: int):
    elon_like, created = ElonLike.objects.get_or_create(elon_id=elon_id, user=request.user)
    if not created:
        elon_like.delete()
    return redirect(request.META.get('HTTP_REFERER', 'home'))