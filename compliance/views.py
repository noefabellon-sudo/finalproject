from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Compliance
from .forms import ComplianceForm

@login_required
def compliance_list(request):
    items = Compliance.objects.all()
    return render(request, 'compliance/list.html', {'items': items})

@login_required
def compliance_create(request):
    form = ComplianceForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('compliance_list')
    return render(request, 'compliance/form.html', {'form': form})

@login_required
def compliance_update(request, pk):
    item = get_object_or_404(Compliance, pk=pk)
    form = ComplianceForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect('compliance_list')
    return render(request, 'compliance/form.html', {'form': form})

@login_required
def compliance_delete(request, pk):
    item = get_object_or_404(Compliance, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('compliance_list')
    return render(request, 'compliance/delete.html', {'item': item})

 