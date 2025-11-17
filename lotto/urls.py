from django.urls import path
from . import views

app_name = "lotto"

urlpatterns = [
    path("", views.index, name="index"),
    path("buy/", views.buy_ticket, name="buy_ticket"),
    path("result/", views.check_result, name="check_result"),
    path("thanks/<int:ticket_id>/", views.thank_you, name="thank_you"),
]