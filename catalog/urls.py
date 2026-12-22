from django.urls import path

from .views import (
    CookCreateView,
    CookDeleteView,
    CookDetailView,
    CookExperienceUpdateView,
    CookListView,
    DishCreateView,
    DishDeleteView,
    DishDetailView,
    DishListView,
    DishTypeCreateView,
    DishTypeDeleteView,
    DishTypeListView,
    DishTypeUpdateView,
    DishUpdateView,
    IndexView,
    ToggleDishCookView,
)

app_name = "catalog"

urlpatterns = [
    path("", IndexView.as_view(), name="index"),
    # Dish types
    path("dish-types/", DishTypeListView.as_view(), name="dish-type-list"),
    path(
        "dish-types/create/",
        DishTypeCreateView.as_view(),
        name="dish-type-create"
    ),
    path(
        "dish-types/<int:pk>/update/",
        DishTypeUpdateView.as_view(),
        name="dish-type-update",
    ),
    path(
        "dish-types/<int:pk>/delete/",
        DishTypeDeleteView.as_view(),
        name="dish-type-delete",
    ),
    # Dishes
    path("dishes/", DishListView.as_view(), name="dish-list"),
    path("dishes/<int:pk>/", DishDetailView.as_view(), name="dish-detail"),
    path(
        "dishes/create/",
        DishCreateView.as_view(),
        name="dish-create"
    ),
    path(
        "dishes/<int:pk>/update/",
        DishUpdateView.as_view(),
        name="dish-update"
    ),
    path(
        "dishes/<int:pk>/delete/",
        DishDeleteView.as_view(),
        name="dish-delete"
    ),
    path(
        "dishes/<int:pk>/toggle-cook/",
        ToggleDishCookView.as_view(),
        name="dish-toggle-cook",
    ),
    # Cooks
    path("cooks/", CookListView.as_view(), name="cook-list"),
    path("cooks/<int:pk>/", CookDetailView.as_view(), name="cook-detail"),
    path("cooks/create/", CookCreateView.as_view(), name="cook-create"),
    path(
        "cooks/<int:pk>/update-experience/",
        CookExperienceUpdateView.as_view(),
        name="cook-update-experience",
    ),
    path(
        "cooks/<int:pk>/delete/",
        CookDeleteView.as_view(),
        name="cook-delete"
    ),
]
