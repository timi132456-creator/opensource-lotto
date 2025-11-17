from django.shortcuts import render, redirect, get_object_or_404
from .models import LottoRound, Ticket
import random

def index(request):
    latest_round = LottoRound.objects.order_by("-round_no").first()
    return render(request, "lotto/index.html", {"latest_round": latest_round})

def buy_ticket(request):
    current_round = LottoRound.objects.order_by("-round_no").first()

    if request.method == "POST":
        buyer_name = request.POST.get("name")
        mode = request.POST.get("mode")

        if mode == "auto":
            nums = sorted(random.sample(range(1, 46), 6))
        else:
            nums = []
            for i in range(1, 7):
                n = int(request.POST.get(f"num{i}", 0))
                nums.append(n)
            nums = sorted(nums)

        ticket = Ticket.objects.create(
            round=current_round,
            buyer_name=buyer_name,
            is_auto=(mode == "auto"),
            numbers=",".join(map(str, nums))
        )
        return redirect("lotto:thank_you", ticket_id=ticket.id)

    return render(request, "lotto/buy.html", {"round": current_round})


def check_result(request):
    context = {}
    if request.method == "POST":
        round_no = int(request.POST.get("round_no"))
        nums_str = request.POST.get("numbers")

        lotto_round = get_object_or_404(LottoRound, round_no=round_no)
        fake_ticket = Ticket(
            round=lotto_round,
            buyer_name="",
            is_auto=False,
            numbers=nums_str.replace(" ", "")
        )
        context["round"] = lotto_round
        context["numbers"] = fake_ticket.numbers_list()
        context["rank"] = fake_ticket.get_rank()

    return render(request, "lotto/result.html", context)


def thank_you(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    return render(request, "lotto/thankyou.html", {"ticket": ticket})