from django.shortcuts import render
from .forms import ContactForm
from django.core.mail import send_mail

# Create your views here.
def about_me_view(request):
    return render(request, 'pages/about_me.html')

def experience_view(request):
    return render(request, 'pages/experience.html')

def contact_view(request):
    # POST: the visitor has submitted the form
    if request.method == "POST":
        form = ContactForm(request.POST)
        # Django validates all files and returns a dictionary with the cleaned data
        if form.is_valid():
            # Extract the cleaned data from the form
            name = form.cleaned_data['name']
            # Challenge add the rest attributes
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            # Build the email message
            message_body = (
                f'You have a new message from yourPortfolio Contact form. \n\n'
                f'Name: {name}\n'
                f'Email: {email}\n'
                f'Message: \n {message}'
            )
            # Try to send the Email
            try:
                send_mail(
                    "Bingo the recruiters are looking for you", #Subject
                    message_body, # Message body
                    email, # Form: visitor's email address
                    ['hernandez.lina@uabc.edu.mx'], #To: tou email address
                )
                # Success: Reset the form and show a confirmation message
                form = ContactForm() # Reset the form
                return render(request, "pages/contact.html", {"form": form})
            except Exception:
                # Send email failes: pass error message to the template
                return render(request, "pages/contact.html", {"form": form})
        else:
            # form is not valid: pass the form with errors to the template
            return render(request, "pages/contact.html", {"form": form})
    else:
        form = ContactForm()
        return render(request, 'pages/contact.html', {'form': form})

