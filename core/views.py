from django.http import HttpResponse
from django.shortcuts import render
from formtools.wizard.views import SessionWizardView
from core.forms import GuestDetailForm

# Create your views here.
class BookingWizardView(SessionWizardView):
    form_list = [GuestDetailForm]
    template_name = 'core/index.html'
    
    def done(self, form_list, **kwargs):
        return HttpResponse("Form Submitted!")