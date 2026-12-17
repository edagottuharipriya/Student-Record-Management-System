from django.shortcuts import render, redirect
from .models import FeeRecord
from .forms import FeeForm


def fee_list(request):
    records = FeeRecord.objects.select_related('student').all()
    return render(request, 'fees/fee_list.html', {
        'records': records
    })


def add_fee(request):
    if request.method == 'POST':
        form = FeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fee_list')
    else:
        form = FeeForm()

    return render(request, 'fees/fee_form.html', {
        'form': form,
        'title': 'Add Fee Record'
    })
