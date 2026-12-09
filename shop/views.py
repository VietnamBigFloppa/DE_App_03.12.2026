from django.shortcuts import render, get_object_or_404, redirect
from django.db import DatabaseError
from .models import Partner
from .forms import PartnerForm


def home_view(request):
    partners = Partner.objects.all()

    for partner in partners:
        count = sum(sale.quantity for sale in partner.partnerproduct_set.all())

        if count > 300000:
            partner.discount_value = 15
        elif count >= 50000:
            partner.discount_value = 10
        elif count >= 10000:
            partner.discount_value = 5
        else:
            partner.discount_value = 0

    return render(request, "index.html", {"partners": partners})


def partner_form(request, pk=None):
    partner = None

    if pk is not None:
        partner = get_object_or_404(Partner, pk=pk)

    if request.method == "POST":
        form = PartnerForm(request.POST, instance=partner)

        if form.is_valid():
            try:
                form.save()
            except DatabaseError:
                form.add_error(None, "Ошибка сохранения")
            else:
                return redirect("/")
    else:
        form = PartnerForm(instance=partner)

    return render(request, "partner_form.html", {"form": form})


def history_view(request, pk):
    partner = get_object_or_404(Partner, pk=pk)
    sales = partner.partnerproduct_set.all().order_by("-sale_date")

    return render(request, "history.html", {
        "partner": partner,
        "sales": sales
    })