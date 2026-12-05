from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

app_name = 'djangoapp'

urlpatterns = [
    path('login', views.login_user, name='login'),
    path('logout', views.logout_request, name='logout'),
    path('get_dealer_reviews/<int:dealer_id>', views.get_dealer_reviews, name='get_dealer_reviews'),
    path('get_dealers', views.get_dealerships, name='get_dealers'),
    path('get_dealer_details/<int:dealer_id>', views.get_dealer_details, name='get_dealer_details'),
    path('get_dealers/<str:state>', views.get_dealerships_by_state, name='get_dealerships_by_state'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    path('get_cars', views.get_cars, name='get_cars'),
]

urlpatterns += [
    path('add_review', views.add_review, name='add_review'),
]
