from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, Http404
from .models import Category, Rate


# Create your views here.
def index(request):
    rates = Rate.objects.all()
    return render(request, 'rates/index.html', {'rates': rates})
    # return HttpResponse([f'{rate}<br>' for rate in rates])


def single_rate(request, rate_id):
    # try:
    #     rate = Rate.objects.get(pk=rate_id)
    #     return render(request, 'rates/single_rate.html', {'rate': rate})
    # except Rate.DoesNotExist:
    #     raise Http404()

    rate = get_object_or_404(Rate, pk=rate_id)
    return render(request, 'rates/single_rate.html', {'rate': rate})