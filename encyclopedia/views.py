from django.shortcuts import render, redirect
import markdown2
from . import util
import random


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def title(request, title_name):
    entries = util.list_entries()
    try:
        content = markdown2.markdown(util.get_entry(title_name))
    except:
        return render(request, "encyclopedia/error.html")
    
    for entry in entries:
        if entry == title_name:
            if content != None:
                return render(request, "encyclopedia/title.html", {
                    "title_name": title_name,
                    "content": content
                })
    return render(request, "encyclopedia/error.html")

def search(request):
    entries = util.list_entries()
    query = request.GET.get('q', '')
    if query is None:
        return render(request, "encyclopedia/error.html")
    if query in entries:
        return redirect('title', title_name=query)
    substring_list = []
    for entry in entries:
        if query.lower() in entry.lower():  
            substring_list.append(entry)
    return render(request, "encyclopedia/index.html", {
        "entries": substring_list
    })

def new_page(request):
    entries = util.list_entries()
    if request.method == "POST":
        title = request.POST.get('title')
        text  = request.POST.get('text')
        if title == None or text == None:
            return render(request, "encyclopedia/error.html")
        if title in entries:
            return render(request, "encyclopedia/new_page.html", {
                "error" : "Entry already exists"
            })
        util.save_entry(title, text)
        return redirect('index')
        
    return render(request, 'encyclopedia/new_page.html')

def edit(request, title_name):
    if request.method == "POST":
        
        text = request.POST.get('text')
        util.save_entry(title_name, text)
        return redirect("title", title_name=title_name)
    
    content = util.get_entry(title_name)

    return render(request, "encyclopedia/edit.html", { 
        "title_name": title_name,
        "content": content
    })

def random_page(request):
    entries = util.list_entries()
    random_entry = random.choice(entries)
    return redirect('title', title_name=random_entry)