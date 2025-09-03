from django.shortcuts import render, redirect
from .forms import RegisterSeriesForm
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from series_app.models import Dads_Series
from django.urls import reverse_lazy


class RegistrarSerieView(CreateView):
    model = Dads_Series
    form_class = RegisterSeriesForm
    template_name = 'registrar_serie.html'
    success_url = reverse_lazy('home_inicio')



class HomeView(ListView):
    model = Dads_Series
    template_name = 'home.html'
    context_object_name = 'series'  # nome para usar no template
