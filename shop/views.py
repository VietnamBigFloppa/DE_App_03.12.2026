from django.shortcuts import render
from .models import Partner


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