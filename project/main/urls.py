from django.urls import path

from .views import (home, elon_detail, elon_by_category, add_elon, update_elon,
                    delete_elon, save_comment, update_comment, delete_comment, add_like_for_new)


urlpatterns = [
    path('', home, name='home'),
    path('elons/<int:elon_id>/', elon_detail, name='detail'),
    path('elons/<int:elon_id>/update/', update_elon, name='update_elon'),
    path('elons/<int:elon_id>/delete/', delete_elon, name='delete_elon'),
    path('elons/add/', add_elon, name='add_elon'),
    path('elons/add/<int:elon_id>/like/', add_like_for_new, name='add_like_for_new'),


    path('elons/<int:elon_id>/comment/add/', save_comment, name='save_comment'),
    path('elons/<int:elon_id>/comment/<int:comment_id>/update/', update_comment, name='update_comment'),
    path('elons/comment/<int:comment_id>/delete/', delete_comment, name='delete_comment'),

    path('categories/<int:category_id>/', elon_by_category, name='elon_by_category'),
]