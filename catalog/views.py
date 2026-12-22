from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View

from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from .forms import (
    CookCreationForm,
    CookExperienceUpdateForm,
    DishForm,
    DishTypeForm,
)

from .models import Dish, DishType

Cook = get_user_model()


class IndexView(TemplateView):
    template_name = "catalog/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["num_dishes"] = Dish.objects.count()
        context["num_cooks"] = Cook.objects.count()
        context["num_dish_types"] = DishType.objects.count()

        num_visits = self.request.session.get("num_visits", 0) + 1
        self.request.session["num_visits"] = num_visits
        context["num_visits"] = num_visits
        return context


# --- DishType ---


class DishTypeListView(LoginRequiredMixin, ListView):
    model = DishType
    context_object_name = "dish_type_list"
    template_name = "catalog/dish_type_list.html"
    paginate_by = 10


class DishTypeCreateView(LoginRequiredMixin, CreateView):
    model = DishType
    form_class = DishTypeForm
    template_name = "catalog/dish_type_form.html"
    success_url = reverse_lazy("catalog:dish-type-list")


class DishTypeUpdateView(LoginRequiredMixin, UpdateView):
    model = DishType
    form_class = DishTypeForm
    template_name = "catalog/dish_type_form.html"
    success_url = reverse_lazy("catalog:dish-type-list")


class DishTypeDeleteView(LoginRequiredMixin, DeleteView):
    model = DishType
    template_name = "catalog/dish_type_confirm_delete.html"
    success_url = reverse_lazy("catalog:dish-type-list")


# --- Dish ---


class DishListView(LoginRequiredMixin, ListView):
    model = Dish
    context_object_name = "dish_list"
    template_name = "catalog/dish_list.html"
    paginate_by = 10

    def get_queryset(self):
        queryset = (
            Dish.objects.select_related("dish_type")
            .prefetch_related("cooks")
        )
        name = self.request.GET.get("name", "").strip()
        if name:
            queryset = queryset.filter(name__icontains=name)
        return queryset


class DishDetailView(LoginRequiredMixin, DetailView):
    model = Dish
    template_name = "catalog/dish_detail.html"

    def get_queryset(self):
        return (
            Dish.objects.select_related("dish_type")
            .prefetch_related("cooks")
        )


class DishCreateView(LoginRequiredMixin, CreateView):
    model = Dish
    form_class = DishForm
    template_name = "catalog/dish_form.html"
    success_url = reverse_lazy("catalog:dish-list")


class DishUpdateView(LoginRequiredMixin, UpdateView):
    model = Dish
    form_class = DishForm
    template_name = "catalog/dish_form.html"
    success_url = reverse_lazy("catalog:dish-list")


class DishDeleteView(LoginRequiredMixin, DeleteView):
    model = Dish
    template_name = "catalog/dish_confirm_delete.html"
    success_url = reverse_lazy("catalog:dish-list")


class ToggleDishCookView(LoginRequiredMixin, View):
    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        dish = get_object_or_404(Dish, pk=pk)
        if request.user in dish.cooks.all():
            dish.cooks.remove(request.user)
        else:
            dish.cooks.add(request.user)
        return redirect("catalog:dish-detail", pk=dish.pk)


# --- Cook ---


class CookListView(LoginRequiredMixin, ListView):
    model = Cook
    context_object_name = "cook_list"
    template_name = "catalog/cook_list.html"
    paginate_by = 10


class CookDetailView(LoginRequiredMixin, DetailView):
    model = Cook
    template_name = "catalog/cook_detail.html"

    def get_queryset(self):
        return Cook.objects.prefetch_related("dishes__dish_type")


class CookCreateView(LoginRequiredMixin, CreateView):
    model = Cook
    form_class = CookCreationForm
    template_name = "catalog/cook_form.html"
    success_url = reverse_lazy("catalog:cook-list")


class CookExperienceUpdateView(LoginRequiredMixin, UpdateView):
    model = Cook
    form_class = CookExperienceUpdateForm
    template_name = "catalog/cook_form.html"

    def get_success_url(self):
        return reverse_lazy(
            "catalog:cook-detail",
            kwargs={"pk": self.object.pk},
        )


class CookDeleteView(LoginRequiredMixin, DeleteView):
    model = Cook
    template_name = "catalog/cook_confirm_delete.html"
    success_url = reverse_lazy("catalog:cook-list")
