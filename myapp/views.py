from django.shortcuts import redirect, render

from .forms import EntryForm
from .models import Entry
from .sms import send_sms


def guestbook(request):
    if request.method == "POST":
        form = EntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("guestbook")
    else:
        form = EntryForm()

    entries = Entry.objects.order_by("-pk")
    return render(request, "myapp/guestbook.html", {"form": form, "entries": entries})


def test_sms_view(request):
    context = {}

    if request.method == "POST":
        phone = request.POST.get("phone", "").strip()
        message = request.POST.get("message", "").strip()

        # Basic check for +63 format
        if phone.startswith("09") and len(phone) == 11:
            phone = "+63" + phone[1:]

        try:
            send_sms(recipients=[phone], message=message)
            context["status"] = "success"
        except Exception as e:
            context["status"] = "error"
            context["error_message"] = str(e)

    return render(request, "myapp/test_sms.html", context)