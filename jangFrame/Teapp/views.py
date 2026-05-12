from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request): #---------------------------> That is static data, we had fatched before..
    varity = [
        {"massala tea" : 40, "desi tea" : 10, "nimbu tea" : 5, "cold tea" : 70}
        ]
    return HttpResponse(varity)


# now we are going to fatch data dynamecally from models we registerd 
# and as our api based dynamecally

# so we will do it in api section
