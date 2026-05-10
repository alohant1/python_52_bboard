from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, re_path, include
from django.views.decorators.cache import cache_page
from django.views.generic import CreateView
from django.conf.urls.static import static
from django.conf import settings
from rest_framework.routers import DefaultRouter

from bboard.models import Bb
from bboard.views import (index, BbDetailView,
                          BbCreateView, BbRubricBbsView, BbUpdateView,
                          BbDeleteView, CreateRub, rubrics, bbs, search, api_rubrics,
                          api_rubrics_detail, APIRubrics, APIRubricDetail,
                          APIRubricViewSet, by_rubric, )

app_name = 'bboard'

router = DefaultRouter()
router.register('rubrics', APIRubricViewSet)

urlpatterns = [
    # path('api/v1/rubrics/<int:pk>/', api_rubrics_detail),
    # path('api/v1/rubrics/', api_rubrics),
    #
    # path('api/v1/rubrics/<int:pk>/', APIRubricDetail.as_view()),
    # path('api/v1/rubrics/', APIRubrics.as_view()),
    path('api/v1/', include(router.urls)),


    path('add/', BbCreateView.as_view(), name='add'),
    path('rubrics/', rubrics, name='rubrics'),
    path('bbs/<int:rubric_id>', bbs, name='bbs'),


    path('create/', CreateRub.as_view(), name='create_rubric'),
    path('update/<int:pk>', BbUpdateView.as_view(), name='update'),
    path('delete/<int:pk>', BbDeleteView.as_view(), name='delete'),

    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),
    # path('<int:rubric_id>/', by_rubric, name='by_rubric'),
    # path('detail/<int:pk>/', cache_page(60 * 1)(BbDetailView.as_view()), name='detail'),
    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),
    path('accounts/login/', LoginView.as_view(), name='login'),
    path('accounts/logout/', LogoutView.as_view(next_page='bboard:index'), name='logout'),

    path('', index, name='index'),

    path('search/', search, name='search'),
]


