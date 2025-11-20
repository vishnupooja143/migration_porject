from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import migration_table
from .forms import Form1  # Import the Form1 form from forms.

def vishnu(request):
    return HttpResponse('hello vishnu vardhan')

def entry_page(request):
    return render(request, 'entry_page.html')

def entry_page1(request):
    return render(request, 'new_entry_page.html')

def insert_page(request):
    if request.method == 'POST':
        Cust_name = request.POST.get('Cust_name')
        Mob_no = request.POST.get('Mob_no')
        if not Cust_name or not Mob_no:
            return HttpResponse("Error: Both fields are required.", status=400)
        new_entry = migration_table(Cust_name=Cust_name, Mob_no=Mob_no)
        new_entry.save()
        return HttpResponse("Data stored successfully!")
        # if form.is_valid():
            # Option 1: Save using the form
            # form.save()  # This automatically saves the data to migration_table

            # Optionally, redirect or show success message
            # return HttpResponse("Data stored successfully!")

            # Option 2 (Alternative): Save manually using the model
            # Cust_name = form.cleaned_data['Cust_name']
            # Mob_no = form.cleaned_data['Mob_no']
            # migration_table.objects.create(Cust_name=Cust_name, Mob_no=Mob_no)
            # return HttpResponse("Data stored successfully!")

    else:
         return render(request, 'entry_page.html')
# def insert_page1(request):
#     if request.method == 'POST':
#         form = form1(request.POST)
#         return HttpResponse(form)
#         # if form.is_valid():
#         #     # Save the form data or perform some action
#         #     form.save()
#         #     return HttpResponse('success')  # Redirect to a success page after saving
#         # else:
#         #     # If form is not valid, render the same form with errors
#         #    return HttpResponse('loop error')

#     else:
#         # If GET request, return an empty form
#         form = form1()
#         return HttpResponse('main error')
def entry_page1(request):
    if request.method == 'POST':
        form = Form1(request.POST)
        if form.is_valid():
            form.save()  # Save the form data to the 'own_table' model in the database
            return HttpResponse("Data stored successfully!")
        else:
            # If form is invalid, re-render the form with errors
            return render(request, 'new_entry_page.html', {'form': form})
    else:
        # Initialize an empty form for GET request
        form = Form1()
        return render(request, 'new_entry_page.html', {'form': form})