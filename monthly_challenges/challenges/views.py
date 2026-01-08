from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
from django.template.loader import render_to_string

# Create your views here.


# def january(request):
#     return HttpResponse("Eat no meat for entire month")


# def february(request):
#     return HttpResponse("Walk for atlest 20 minutes aday")


# def march(request):
#     return HttpResponse("Learn Django atlest 20 min a day")

monthly_challenge = {"january": "Eat no meat for entire month",
                     "february": "Walk for atlest 20 minutes aday",
                     "march": "Learn Django atlest 20 min a day",
                     "april": "Learn machine learning",
                     "may": "build AI agents ",
                     "june": "Read motivational books at least a apage ",
                     "july": "visit different beautiful scenaries in South Africa",
                     "august": "Meditate , listen to music and relax the body",
                     "september": "Eat alot of fruits and greens vegetables",
                     "october": "Eat as much proteins that i can eat",
                     "november": None,
                     "december": "Enjoy all the holidays in the month with our family"}


def index(request):
    # list_items = ""
    months = list(monthly_challenge.keys())
    # for month in months:
    #     month_val = month.capitalize()
    # url_link = reverse("month_challenge", args=[month])
    #     list_items += f"<li><a href='{url_link}'>{month_val}</a></li>"

    # resultant_data = f"<ul>{list_items}</ul>"
    # return HttpResponse(resultant_data)
    return render(request, "challenges/index.html", {
        "monthly_challenge": months
    })


def monthly_challenge_by_number(request, month):
    months = list(monthly_challenge.keys())
    if month > len(months):
        return HttpResponseNotFound("invalid month")
    redirect_month = months[month-1]
    redirect_path = reverse('month_challenge', args=[redirect_month])
    return HttpResponseRedirect(redirect_path)


def monthly_challenges(request, month):
    try:
        text_challenge = monthly_challenge[month]
        return render(request, "challenges/challenge.html", {
            "text": text_challenge,
            "month_name": month.capitalize()
        })
    # response_data = render_to_string("challenges/challenge.html")
    # return HttpResponse(response_data)
    except:
        respons_data = render_to_string("404.html")
        return HttpResponseNotFound(respons_data)
