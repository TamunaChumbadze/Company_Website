from django.shortcuts import render
from django.views.generic import TemplateView

# ჯანგოს ქომუნითი გაყოფილია 2 ნაწილად  - ფანქშენ ბეიზდ ვიუ და კლას ბეიზდ ვიუ. 
# ფანქშენ ბეიზდ ვიუ არის ჩვეულებრივი ფანქშენი რომელიც იღებს რექუესტს და რითერნს რესპონსს. 
# კლას ბეიზდ ვიუ არის კლასის ფორმა რომელიც მემკვიდრეობით იღებს ჯანგოს ვიუს კლასს 
# და მასში გვაქვს მეთოდები რომლებიც იწერება იმის მიხედვით თუ რა ტიპის რექუესტი გვინდა რომ მივიღოთ. 
# მაგალითად get მეთოდი get რექუესტისთვის, post მეთოდი post რექუესტისთვის და ა.შ.

def home_page_view(request): # fanction based view
    context = {
        "inventory_list": ["Widget 1", "Widget 2", "Widget 3"],
        "greeting": "THAnk you FOR visitING",
    }
    return render(request, "home.html", context)

class AboutPageView(TemplateView): # class based view
    template_name = "about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["contact_address"] = "123 Main St, Anytown, USA"
        context["phone_number"] = "(123) 456-7890"
        return context