from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Item
from .forms import ItemForm


def home(request):
    lost_items  = Item.objects.filter(status='LOST',  is_resolved=False).order_by('-date_reported')[:5]
    found_items = Item.objects.filter(status='FOUND', is_resolved=False).order_by('-date_reported')[:5]
    context = {
        'lost_items':     lost_items,
        'found_items':    found_items,
        'lost_count':     Item.objects.filter(status='LOST',  is_resolved=False).count(),
        'found_count':    Item.objects.filter(status='FOUND', is_resolved=False).count(),
        'resolved_count': Item.objects.filter(is_resolved=True).count(),
    }
    return render(request, 'items/home.html', context)


def lost_list(request):
    items    = Item.objects.filter(status='LOST', is_resolved=False).order_by('-date_reported')
    query    = request.GET.get('q', '')
    category = request.GET.get('category', '')
    if query:
        items = items.filter(title__icontains=query) | items.filter(description__icontains=query)
    if category:
        items = items.filter(category=category)
    return render(request, 'items/lost_list.html', {'items': items, 'query': query, 'category': category})


def found_list(request):
    items    = Item.objects.filter(status='FOUND', is_resolved=False).order_by('-date_reported')
    query    = request.GET.get('q', '')
    category = request.GET.get('category', '')
    if query:
        items = items.filter(title__icontains=query) | items.filter(description__icontains=query)
    if category:
        items = items.filter(category=category)
    return render(request, 'items/found_list.html', {'items': items, 'query': query, 'category': category})


def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    similar_items = Item.objects.filter(
        category=item.category,
        status=item.status,
        is_resolved=False
    ).exclude(pk=pk)[:3]
    return render(request, 'items/item_detail.html', {'item': item, 'similar_items': similar_items})


@login_required
def report_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.reported_by = request.user
            item.save()
            messages.success(request, f'Item "{item.title}" reported successfully!')
            return redirect('item_detail', pk=item.pk)
    else:
        form = ItemForm(initial={'status': request.GET.get('status', '')})
    return render(request, 'items/report_item.html', {'form': form})


@login_required
def my_items(request):
    items = Item.objects.filter(reported_by=request.user).order_by('-date_reported')
    return render(request, 'items/my_items.html', {'items': items})


@login_required
def mark_resolved(request, pk):
    item = get_object_or_404(Item, pk=pk, reported_by=request.user)
    item.is_resolved = True
    item.save()
    messages.success(request, f'"{item.title}" marked as resolved!')
    return redirect('my_items')
