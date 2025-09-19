from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import HttpResponse, Http404
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .models import Category, CategoryImage
from .forms import CategoryForm, ImageUploadForm
import os


class CategoryListView(ListView):
    model = Category
    template_name = 'categories/category_list.html'
    context_object_name = 'categories'
    paginate_by = 12


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'categories/category_detail.html'
    context_object_name = 'category'


# @method_decorator(login_required, name='dispatch')
class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'categories/category_form.html'
    success_url = reverse_lazy('category_list')

    def form_valid(self, form):
        messages.success(self.request, 'Категория успешно создана!')
        return super().form_valid(form)


# @method_decorator(login_required, name='dispatch')
class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'categories/category_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Категория успешно обновлена!')
        return super().form_valid(form)


# @method_decorator(login_required, name='dispatch')
class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'categories/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Категория успешно удалена!')
        return super().delete(request, *args, **kwargs)


# @login_required
def upload_images(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            images = form.cleaned_data["images"]  # список файлов
            for f in images:
                CategoryImage.objects.create(category=category, image=f)
            messages.success(request, "Файлы успешно загружены")
            return redirect("category_detail", pk=pk)
        else:
            messages.error(request, "Ошибка загрузки файлов")
    else:
        form = ImageUploadForm()

    return render(request, "categories/upload_images.html", {"form": form, "category": category})



# @login_required
def delete_image(request, pk):
    image = get_object_or_404(CategoryImage, pk=pk)
    category_pk = image.category.pk

    if request.method == 'POST':
        image.delete()
        messages.success(request, 'Изображение успешно удалено!')
        return redirect('category_detail', pk=category_pk)

    return render(request, 'categories/image_confirm_delete.html', {
        'image': image
    })


def download_image(request, pk):
    image = get_object_or_404(CategoryImage, pk=pk)

    if not image.image or not os.path.exists(image.image.path):
        raise Http404("Изображение не найдено")

    with open(image.image.path, 'rb') as f:
        response = HttpResponse(f.read(), content_type='application/octet-stream')
        response['Content-Disposition'] = f'attachment; filename="{os.path.basename(image.image.name)}"'
        return response