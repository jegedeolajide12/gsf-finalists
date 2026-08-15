from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Finalist
from .forms import FinalistForm
from .utils import generate_qr_code
from django.views.generic import TemplateView
from django.contrib.auth.decorators import login_required

class HomePageView(TemplateView):
    template_name = "pages/home.html"


class AboutPageView(TemplateView):
    template_name = "pages/about.html"



@login_required
def finalist_detail(request, slug):
    finalist = get_object_or_404(Finalist, slug=slug)
    return render(request, 'finalists/detail.html', {'finalist': finalist})

@login_required
def print_qr_codes(request):
    finalists = Finalist.objects.all()
    return render(request, 'finalists/print.html', {'finalists': finalists})

@login_required
def dashboard(request):
    if request.method == 'POST':
        form = FinalistForm(request.POST, request.FILES)
        if form.is_valid():
            finalist = form.save(commit=False)
            # Generate QR code after saving (slug will be set in save)
            finalist.save()
            if not finalist.qr_code:
                generate_qr_code(finalist)
                finalist.save()
            messages.success(request, f'Finalist "{finalist.name}" created successfully!')
            return redirect('dashboard')
    else:
        form = FinalistForm()

    finalists = Finalist.objects.all().order_by('-id')
    context = {
        'form': form,
        'finalists': finalists,
    }
    return render(request, 'finalists/dashboard.html', context)

def delete_finalist(request, pk):
    finalist = get_object_or_404(Finalist, pk=pk)
    finalist.delete()
    messages.success(request, f'Finalist "{finalist.name}" deleted.')
    return redirect('dashboard')