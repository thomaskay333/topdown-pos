from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
# Create your views here.

yacht_options = {
    "yacht1": ["option1", "option2", "option3"],
    "yacht2": ["optionA", "optionB", "optionC"],
    "yacht3": ["optionX", "optionY", "optionZ"],
    "yacht4": ["optionJ", "optionK", "optionL"]
}
main_menu_options = ["View all Yachts", "Contact Us", "Request a quote"]
def yacht_option(request, yacht):
    #options = yacht_options.get(yacht)
    try:
        options = yacht_options[yacht]
       
        #yacht_text = yacht_options[yacht]
        checkbox_list = []
        html = f"<h2>Options for {yacht}:</h2>"
        for option in options:
            html += f"<input type='checkbox'>{option}"
        
        return HttpResponse(html)      
        #return HttpResponse(response_data)
        #return HttpResponse(options)
    except:
        return HttpResponseNotFound("<h3>Error 404: Yacht not found</h3>")
    
   
   
def yacht_options_by_number(request, yacht):
    yachts = list(yacht_options.keys())
    if yacht > len(yachts):
        return HttpResponseNotFound("<h3>Error 404: Yacht not found</h3>")
    redirect_yacht = yachts[yacht - 1]
    redirect_path = reverse('yacht_option', args=[redirect_yacht])
    return HttpResponseRedirect(redirect_path)

def yacht_menu(request):
    yacht_list = list(yacht_options.keys())
    context = f"<ul>"
    for yacht in yacht_list:
        reverse_path = reverse('yacht_option', args=[yacht])
        context += f"<li><a href='{reverse_path}'>{yacht}</a></li>"
    context += "</ul>"  
    return HttpResponse(f"<h1>Yacht Menu</h1>{context}")  

def main_menu(request_):
    context = f"<ul>"
    for option in main_menu_options:
        if option == "View all Yachts":
            reverse_path = reverse('yacht_menu')
            context += f"<li><a href='{reverse_path}'>{option}</a></li>"
        elif option == "Contact Us":
            reverse_path = reverse('contact_us')
            context += f"<li><a href='{reverse_path}'>{option}</a></li>"
        elif option == "Request a quote":
            reverse_path = reverse('request_quote')
            context += f"<li><a href='{reverse_path}'>{option}</a></li>"
    context += "</ul>"
    return HttpResponse(f"<h1>Main Menu</h1>{context}")
def contact_us(request):
    return HttpResponse("<h1>Contact Us</h1><p>Email: KarlsFancyGoods@hotmail.co.uk</p><p>Phone: 01254 123456</p>")

def request_quote(request):
    return HttpResponse("<h1>Request a Quote</h1><p>Please fill out the form below to request a quote.</p> <br> <form> Name: <input type='text' name='name'><br> Email: <input type='email' name='email'><br> Yacht Model: <input type='text' name='yacht_model'><br> Options Required: <input type='text' name='options_required'><br> <input type='submit' value='Submit'> </form>")

        
    

  
    

    #yacht_list = list(yacht_options.keys())
    #context = {'yacht_list': yacht_list}
    #return render(request, 'yacht_options/menu.html', context)
   #def options(request, yacht):
