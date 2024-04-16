from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from .models import TvTitle, TvInfo
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.core.files.storage import FileSystemStorage
from django.conf import settings


def index(request):
    return render(request, 'tvshows/index.html')

class TitleList(ListView):
    model = TvTitle
    template_name = 'tvshows/title.html'
    context_object_name = 'title_list'

    def get_queryset(self):
        queryset = super().get_queryset()
        sort_by = self.request.GET.get('sort', 'highest_rating')

        if sort_by == 'newest':
            queryset = queryset.order_by('-date')  # Sort by newest first
        elif sort_by == 'oldest':
            queryset = queryset.order_by('date')   # Sort by oldest first
        elif sort_by == 'highest_rating':
            queryset = queryset.order_by('-tvinfo__rating')  # Sort by highest rating
        elif sort_by == 'lowest_rating':
            queryset = queryset.order_by('tvinfo__rating')   # Sort by lowest rating
        
        return queryset

class InfoList(ListView):
    model = TvInfo
    template_name =  'tvshows/info.html'

class TitleCreate(CreateView):
    model = TvTitle
    template_name = 'tvshows/title_create_form.html'
    fields = ["title", "date", "photo"]
    success_url = reverse_lazy('titlelist')

    def form_valid(self, form):
        response = super().form_valid(form)
        return response

    def form_valid(self, form):
        if 'photo' in self.request.FILES:
            uploaded_file = self.request.FILES['photo']
            static_dir = settings.STATICFILES_DIRS[0]
            fs = FileSystemStorage(location=static_dir)
            filename = fs.save(uploaded_file.name, uploaded_file)
            photo_path = fs.url(filename)
            form.instance.attraction_photo = photo_path
        return super().form_valid(form)

class TitleDetail(DetailView):
    model = TvTitle
    template_name = 'tvshows/title_detail.html'

class TitleUpdate(UpdateView):
  model = TvTitle
  template_name = "tvshows/title_update_form.html"
  fields = ["title", "date", "photo"]
  success_url = reverse_lazy('titlelist')

class TitleDelete(DeleteView):
  model = TvTitle
  template_name = "tvshows/title_delete_form.html"
  success_url = reverse_lazy("titlelist")

class InfoCreate(CreateView):
    model = TvInfo
    template_name = 'tvshows/info_create_form.html'
    fields = ["title", "name", "review", "rating"]
    success_url = reverse_lazy('titlelist')

    def form_valid(self, form):
        response = super().form_valid(form)
        return response

class InfoDetail(DetailView):
    model = TvInfo
    template_name = 'tvshows/info_detail.html'

class InfoUpdate(UpdateView):
  model = TvInfo
  template_name = "tvshows/info_update_form.html"
  fields = ["title", "name", "review", "rating"]
  success_url = reverse_lazy('titlelist')

class InfoDelete(DeleteView):
  model = TvInfo
  template_name = "tvshows/info_delete_form.html"
  success_url = reverse_lazy("titlelist")

def sitcom_list(request):
    # Fetch all TV titles
    tv_titles = TvTitle.objects.all()

    # Get the sorting criterion from the query parameters
    sort_criteria = request.GET.get('sort', 'highest_rating')  # Default to sorting by highest rating

    # Define default sorting by highest rating
    order_by_criteria = '-rating'

    # Set the sorting criteria based on the selected option
    if sort_criteria == 'lowest_rating':
        order_by_criteria = 'rating'
    elif sort_criteria == 'year_released_asc':
        order_by_criteria = 'date'
    elif sort_criteria == 'year_released_desc':
        order_by_criteria = '-date'

    # Sort the TV titles based on the selected criterion
    sorted_titles = tv_titles.order_by(order_by_criteria)

    # Render the template with sorted TV titles
    return render(request, 'your_app/sitcom_list.html', {'sorted_titles': sorted_titles})