from django.contrib import admin
from .models import LottoRound, Ticket

@admin.register(LottoRound)
class LottoRoundAdmin(admin.ModelAdmin):
    list_display = ("round_no", "draw_date", "winning_numbers", "bonus_number")

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("id", "round", "buyer_name", "numbers", "is_auto", "purchased_at", "get_rank")
    list_filter = ("round", "is_auto")
    search_fields = ("buyer_name", "numbers")