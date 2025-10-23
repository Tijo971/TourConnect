from django.shortcuts import render
from django.views.generic import TemplateView

class IndexView(TemplateView):
    template_name = 'index.html'


class SignupView(TemplateView):
    template_name = 'signup.html'


class LoginView(TemplateView):
    template_name = 'login.html'

class Addcustomer(TemplateView):
    template_name = 'Addcustomer.html'

class Addvenders(TemplateView):
    template_name = 'add_venders.html'

class Addpackages(TemplateView):
    template_name = 'add_packages.html'

class editpackage(TemplateView):
    template_name = 'editpackagedetails.html'

class Editcustomer(TemplateView):
    template_name = 'editcustomer.html'

class TravelPreference(TemplateView):
    template_name = 'travel_preference.html'

class Editpreference(TemplateView):
    template_name = 'edit_travelpreference.html'

class Followup(TemplateView):
    template_name = 'followup.html'

class Enquery(TemplateView):
    template_name = 'enquery.html'

class Editenquery(TemplateView):
    template_name = 'edit_enquery.html'

class vender_categoy(TemplateView):
    template_name = 'vender_category.html'

class edit_vendorcategory(TemplateView):
    template_name = 'edit_venderscategory.html'

class edit_vendors(TemplateView):
    template_name = 'edit_vendors.html'

class venderapproval(TemplateView):
    template_name = 'vendor_approval.html'

class vendorratemanagement(TemplateView):
    template_name = 'vendor_ratemanagement.html'

class editratemanagement(TemplateView):
    template_name = 'edit_ratemanagement.html'

class vendoravailablity(TemplateView):
    template_name = 'availablity_calander.html'

class editvendoravailablity(TemplateView):
    template_name = 'edit_venderavailablity.html'

class packageinclusion(TemplateView):
    template_name = 'packageinclusion.html'

class editpackageinclusion(TemplateView):
    template_name = 'edit_packageinclusion.html'

class dynamicpricing(TemplateView):
    template_name = 'dynamicpricing.html'

class editdynamicpricing(TemplateView):
    template_name = 'editdynamicpricing.html'

class cost_price(TemplateView):
    template_name = 'costing_pricing.html'

class editcostprice(TemplateView):
    template_name = 'editcostpricing.html'

class quotation(TemplateView):
    template_name = 'quotation_management.html'

class quotation_approval(TemplateView):
    template_name = 'quotation_approval.html'

class payment(TemplateView):
    template_name = 'payments.html'

class invoice(TemplateView):
    template_name = 'invoice.html'

class editinvoice(TemplateView):
    template_name = 'edit_invoice.html'

class profile(TemplateView):
    template_name = 'profile.html'


