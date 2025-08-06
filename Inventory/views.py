from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum, F
from .models import Item, Supplier, Category, StockMovement
from .forms import ItemForm, SupplierForm, CategoryForm, StockMovementForm

def dashboard(request):
    total_items = Item.objects.count()
    low_stock_items = Item.objects.filter(current_stock__lt=F('minimum_threshold'))
    total_suppliers = Supplier.objects.count()
    total_stock_value = Item.objects.aggregate(
        total=Sum(F('current_stock') * F('unit_price'))
    )['total'] or 0
    
    recent_movements = StockMovement.objects.select_related('item').order_by('-created_at')[:5]
    
    context = {
        'total_items': total_items,
        'low_stock_count': low_stock_items.count(),
        'low_stock_items': low_stock_items[:5],
        'total_suppliers': total_suppliers,
        'total_stock_value': total_stock_value,
        'recent_movements': recent_movements,
    }
    return render(request, 'inventory/dashboard.html', context)

def item_list(request):
    items = Item.objects.select_related('category', 'supplier').all()
    
    search = request.GET.get('search')
    if search:
        items = items.filter(
            Q(name__icontains=search) | 
            Q(sku__icontains=search) |
            Q(description__icontains=search)
        )
    
    category_filter = request.GET.get('category')
    if category_filter:
        items = items.filter(category_id=category_filter)
    
    low_stock = request.GET.get('low_stock')
    if low_stock:
        items = items.filter(current_stock__lt=F('minimum_threshold'))
    
    paginator = Paginator(items, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search': search,
        'category_filter': category_filter,
        'low_stock': low_stock,
    }
    return render(request, 'inventory/item_list.html', context)

def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    movements = item.stock_movements.order_by('-created_at')[:10]
    
    context = {
        'item': item,
        'movements': movements,
    }
    return render(request, 'inventory/item_detail.html', context)

def item_create(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Item created successfully!')
            return redirect('item_list')
    else:
        form = ItemForm()
    
    return render(request, 'inventory/item_form.html', {'form': form, 'title': 'Add New Item'})

def item_edit(request, pk):
    item = get_object_or_404(Item, pk=pk)
    
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Item updated successfully!')
            return redirect('item_detail', pk=pk)
    else:
        form = ItemForm(instance=item)
    
    return render(request, 'inventory/item_form.html', {'form': form, 'title': 'Edit Item', 'item': item})

def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Item deleted successfully!')
        return redirect('item_list')
    
    return render(request, 'inventory/item_confirm_delete.html', {'item': item})

def supplier_list(request):
    suppliers = Supplier.objects.all()
    
    search = request.GET.get('search')
    if search:
        suppliers = suppliers.filter(
            Q(name__icontains=search) | 
            Q(email__icontains=search)
        )
    
    paginator = Paginator(suppliers, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'inventory/supplier_list.html', {'page_obj': page_obj, 'search': search})

def supplier_detail(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    items = supplier.item_set.all()
    
    return render(request, 'inventory/supplier_detail.html', {'supplier': supplier, 'items': items})

def supplier_create(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier created successfully!')
            return redirect('supplier_list')
    else:
        form = SupplierForm()
    
    return render(request, 'inventory/supplier_form.html', {'form': form, 'title': 'Add New Supplier'})

def supplier_edit(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    
    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier updated successfully!')
            return redirect('supplier_detail', pk=pk)
    else:
        form = SupplierForm(instance=supplier)
    
    return render(request, 'inventory/supplier_form.html', {'form': form, 'title': 'Edit Supplier', 'supplier': supplier})

def supplier_delete(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    
    if request.method == 'POST':
        supplier.delete()
        messages.success(request, 'Supplier deleted successfully!')
        return redirect('supplier_list')
    
    return render(request, 'inventory/supplier_confirm_delete.html', {'supplier': supplier})

def stock_movement_list(request):
    movements = StockMovement.objects.select_related('item').order_by('-created_at')
    
    item_filter = request.GET.get('item')
    if item_filter:
        movements = movements.filter(item_id=item_filter)
    
    movement_type = request.GET.get('movement_type')
    if movement_type:
        movements = movements.filter(movement_type=movement_type)
    
    paginator = Paginator(movements, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    items = Item.objects.all()
    
    context = {
        'page_obj': page_obj,
        'items': items,
        'item_filter': item_filter,
        'movement_type': movement_type,
    }
    return render(request, 'inventory/stock_movement_list.html', context)

def stock_movement_create(request):
    if request.method == 'POST':
        form = StockMovementForm(request.POST)
        if form.is_valid():
            movement = form.save()
            messages.success(request, f'Stock movement recorded successfully!')
            return redirect('stock_movement_list')
    else:
        form = StockMovementForm()
    
    return render(request, 'inventory/stock_movement_form.html', {'form': form, 'title': 'Record Stock Movement'})

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'inventory/category_list.html', {'categories': categories})

def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'inventory/category_form.html', {'form': form, 'title': 'Add New Category'})

