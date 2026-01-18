from django.http import HttpResponseRedirect
from django.shortcuts import render
import requests
from bs4 import BeautifulSoup
from .models import Link
from django.http import HttpResponseRedirect

# Create your views here.
def scrape(request):
    
    if request.method == "POST":
        
        page = request.POST.get('page')
        site = requests.get(page)
        soup = BeautifulSoup(site.text , 'html.parser')
        for link in soup.find_all('a'):
            
            name = link.text
            address = link.string
            Link.objects.create(name=name , address=address)
        return HttpResponseRedirect('/')
    else:
        data = Link.objects.all()
    
    return render(request , 'scraper/result.html',{'data':data})

def delete(request):
    
    Link.objects.all().delete()
    
    return render(request , 'scraper/result.html')




        
   