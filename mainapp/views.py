from django.shortcuts import render
from .models import (
    NavbarConfig,
    CarouselItem,
    EducationSection,
    Product,
    CallToAction,
    Footer
)

# =========================
# Homepage View
# =========================
def index(request):
    """
    Renders the homepage (index.html) with navbar, carousel, education sections,
    products, CTA, and footer.
    """
    navbar = NavbarConfig.objects.first()
    carousel_items = CarouselItem.objects.all()
    sections = EducationSection.objects.all()
    products = Product.objects.all()
    cta = CallToAction.objects.last()
    footer = Footer.objects.last()

    # Process footer links (Details Info column)
    footer_links = []
    if footer and footer.details_info:
        footer_links = [link.strip() for link in footer.details_info.split(",")]

    context = {
        'navbar': navbar,
        'carousel_items': carousel_items,
        'sections': sections,
        'products': products,
        'cta': cta,
        'footer': footer,
        'footer_links': footer_links,
    }

    return render(request, 'mainapp/index.html', context)


# =========================
# Education Dashboard View
# =========================

def education_view(request):
    """
    Renders a separate page for Education Sections (dashboard.html)
    """
    sections = EducationSection.objects.all()
    return render(request, 'mainapp/dashboard.html', {'sections': sections})


# =========================
# Product Dashboard View
# =========================

def product_dashboard(request):
    """
    Renders a page showing only the products (products.html)
    """
    products = Product.objects.all()
    return render(request, 'mainapp/products.html', {'products': products})


from django.shortcuts import render
from .models import NavbarConfig, Footer

# ----------------------------
# Helper function to get common context
# ----------------------------
def get_common_context():
    """Returns navbar, footer, and footer links for all pages."""
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.last()

    footer_links = []
    if footer and footer.details_info:
        footer_links = [link.strip() for link in footer.details_info.split(",")]

    return {
        'navbar': navbar,
        'footer': footer,
        'footer_links': footer_links
    }




     #  ......................... second page...................

from django.shortcuts import render
from .models import NavbarConfig, Footer, OurStory, ContentSection, TeamMember

def ourstory(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.first()
    footer_links = ["Our World", "Our Story", "Activities", "Party Time", "Gallery", "Advisor", "Donate"]

    story = OurStory.objects.last()
    sections = ContentSection.objects.all()
    team_members = TeamMember.objects.all()

    context = {
        "navbar": navbar,
        "footer": footer,
        "footer_links": footer_links,
        "story": story,
        "sections": sections,
        "team_members": team_members,  
    }
    
    return render(request, "mainapp/ourstory.html", context)


 #  ......................... third page...................

from django.shortcuts import render
from .models import NavbarConfig, Footer, Product
def activities(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.first()
    footer_links = ["Our World", "Our Story", "Activities", "Party Time", "Gallery", "Advisor", "Donate"]

    products = Product.objects.all()

    return render(request, "mainapp/activities.html", {
        "navbar": navbar,
        "footer": footer,
        "footer_links": footer_links,
        "products": products
    })

 #  ......................... fourth page...................

from django.shortcuts import render
from .models import NavbarConfig, Footer, PartyTime, PartyContainer, KuralQuote ,PartyIntro
def partytime(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.first()
    footer_links = ["Our World", "Our Story", "Activities", "Party Time", "Gallery", "Advisor", "Donate"]

    content = PartyTime.objects.last() 
    containers = PartyContainer.objects.all().order_by("id")[:4]  
    kural = KuralQuote.objects.last() 
    intro = PartyIntro.objects.last()  

    return render(request, "mainapp/partytime.html", {
        "navbar": navbar,
        "footer": footer,
        "footer_links": footer_links,
        "content": content,
        "containers": containers,
        "kural": kural,
        "intro": intro,
    })


 #  ......................... fifth page...................

from .models import NavbarConfig, Footer, GalleryImage ,ViewParty,PerfectSection

def gallery(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.first()
    footer_links = ["Our World", "Our Story", "Activities", "Party Time", "Gallery", "Advisor", "Donate"]

    images = GalleryImage.objects.all().order_by('-id')
    party = ViewParty.objects.last()  
    section = PerfectSection.objects.last() 

    return render(request, "mainapp/gallery.html", {
        "navbar": navbar,
        "footer": footer,
        "footer_links": footer_links,
        "images": images ,
        "party": party,
        "section": section
    })

 #  ......................... six page...................


from django.shortcuts import render, get_object_or_404
from .models import NavbarConfig, Footer,ScienceBulb,PageFoundSection

def advisor_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.first()
    footer_links = ["Our World", "Our Story", "Activities", "Party Time", "Gallery", "Advisor", "Donate"]


    section = ScienceBulb.objects.last() 
    page = PageFoundSection.objects.prefetch_related('containers').last()

    return render(request, "mainapp/advisor.html", {
        "navbar": navbar,
        "footer": footer,
        "footer_links": footer_links,
        "section": section,
        "page": page
    })

 #  ......................... seven page...................

from django.shortcuts import render
from .models import NavbarConfig, Footer, AdviceTalk, ExpenseTracker , ServiceSection

def donate_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.first()
    footer_links = ["Our World", "Our Story", "Activities", "Party Time", "Gallery", "Advisor", "Donate"]

    section = AdviceTalk.objects.last()
    expense_section = ExpenseTracker.objects.prefetch_related('containers').last()
    service_section = ServiceSection.objects.prefetch_related('containers').last()

    return render(request, 'mainapp/donate.html', {
        'navbar': navbar,
        'footer': footer,
        'footer_links': footer_links,
        'section': section,      
        'expense_section': expense_section,
        'service_section': service_section
    })




#..................... contact........................



from django.shortcuts import render
from django.contrib import messages
from .models import NavbarConfig, Footer

def contact_view(request):
    navbar = NavbarConfig.objects.first()
    footer = Footer.objects.first()

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # (Optional) You can save or send email here later

        messages.success(request, f"Thank you {name}! Your message has been sent successfully 🎉")

    return render(request, 'mainapp/contact.html', {
        'navbar': navbar,
        'footer': footer
    })

