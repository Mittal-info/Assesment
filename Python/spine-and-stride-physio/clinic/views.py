import json
from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q, Count, Sum
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect
from rules.pricing import amount
from .forms import BookingForm, ServiceForm
from .models import TreatmentType, Service, Booking


def home(request):
    return render(request, "home.html", {"types": TreatmentType.objects.all()})


def services(request):
    return render(request, "services.html", {"services": Service.objects.select_related("treatment_type").all()})


def book(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.amount = amount(booking.service.treatment_type.type_no, booking.quantity, booking.home_visit)
            booking.save()
            return render(request, "booking_success.html", {"booking": booking})
    else:
        form = BookingForm()
    return render(request, "book.html", {"form": form})


def search(request):
    q = request.GET.get("q", "").strip()
    results = Booking.objects.none()
    if q:
        results = Booking.objects.filter(
            Q(name__icontains=q) | Q(phone__icontains=q) | Q(service__name__icontains=q)
        ).select_related("service", "service__treatment_type").order_by("-created")
    return render(request, "search.html", {"q": q, "results": results})


def stats(request):
    rows = []
    total_count = 0
    total_amount = Decimal("0.00")
    for treatment_type in TreatmentType.objects.all():
        summary = Booking.objects.filter(
            service__treatment_type=treatment_type,
            status__in=[Booking.STATUS_BOOKED, Booking.STATUS_DONE],
        ).aggregate(count=Count("id"), total=Sum("amount"))
        count = summary["count"] or 0
        value = summary["total"] or Decimal("0.00")
        rows.append({"type": treatment_type, "count": count, "amount": value})
        total_count += count
        total_amount += value
    average = total_amount / total_count if total_count else Decimal("0.00")
    return render(request, "stats.html", {
        "rows": rows, "total_count": total_count, "total_amount": total_amount, "average": average
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect("staff")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get("next") or "staff")
    return render(request, "registration/login.html", {"form": form})


def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("home")


@login_required
@permission_required("clinic.add_service", raise_exception=True)
def service_add(request):
    form = ServiceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Service added successfully.")
        return redirect("services")
    return render(request, "service_form.html", {"form": form, "page_title": "Add Service"})


@login_required
@permission_required("clinic.change_service", raise_exception=True)
def service_edit(request, pk):
    service = get_object_or_404(Service, pk=pk)
    form = ServiceForm(request.POST or None, instance=service)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Service updated successfully.")
        return redirect("services")
    return render(request, "service_form.html", {"form": form, "page_title": "Edit Service"})


@login_required
@permission_required("clinic.delete_service", raise_exception=True)
def service_delete(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == "POST":
        service.delete()
        messages.success(request, "Service deleted successfully.")
        return redirect("services")
    return render(request, "service_confirm_delete.html", {"service": service})


@login_required
def staff(request):
    bookings = Booking.objects.select_related("service", "service__treatment_type").order_by("-created")
    return render(request, "staff.html", {"bookings": bookings, "statuses": Booking.STATUS_CHOICES})


@login_required
@require_POST
@csrf_protect
def update_booking_status(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    try:
        payload = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    new_status = payload.get("status")
    allowed = dict(Booking.STATUS_CHOICES)
    if new_status not in allowed:
        return JsonResponse({"error": "Unknown status"}, status=400)
    booking.status = new_status
    booking.save(update_fields=["status"])
    return JsonResponse({"id": booking.id, "status": booking.status, "amount": f"{booking.amount:.2f}"})
