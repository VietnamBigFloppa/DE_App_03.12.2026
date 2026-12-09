from django.shortcuts import get_object_or_404, redirect, render
from .forms import PartnerForm
from .models import Partner
from django.db import DatabaseError


def home_view(request):
    partners = []

    for partner in Partner.objects.all():
        count = 0

        for sale in partner.partnerproduct_set.all():
            count += sale.quantity

        if count < 10000:
            partner.discount = 0
        elif count < 50000:
            partner.discount = 5
        elif count <= 300000:
            partner.discount = 10
        else:
            partner.discount = 15

        partners.append(partner)

    return render(request, "index.html", {"partners": partners})
def partner_form(request, pk=None):
    partner = None
    if pk is not None:
        partner = get_object_or_404(Partner, pk=pk)

    if request.method == "POST":
        form = PartnerForm(request.POST, instance=partner)
        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = PartnerForm(instance=partner)

    return render(request, "partner_form.html", {"form": form})