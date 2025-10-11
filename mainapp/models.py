from django.db import models

# --- Navbar Main Config ---
class NavbarConfig(models.Model):
    site_name = models.CharField(max_length=120, default="Science Park")
    logo = models.ImageField(upload_to='navbar_logo/', blank=True, null=True)
    contact_btn_text = models.CharField(max_length=60, default="Contact")
    contact_btn_link = models.CharField(max_length=255, default="#")

    def __str__(self):
        return self.site_name


# --- Navbar Items ---
class NavItem(models.Model):
    navbar = models.ForeignKey(NavbarConfig, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=100)
    link = models.CharField(max_length=255, default="#")
    is_donate = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


# --- Carousel Section ---
class CarouselItem(models.Model):
    order = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='carousel/')
    heading = models.CharField(max_length=200, blank=True)
    line1 = models.CharField(max_length=255, blank=True)
    line2 = models.CharField(max_length=255, blank=True)
    line3 = models.CharField(max_length=255, blank=True)
    button_text = models.CharField(max_length=80, default="Discover More")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.order} - {self.heading or 'Slide'}"


# --- Education Section ---
class EducationSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)
    image = models.ImageField(upload_to='sections/')

    def __str__(self):
        return self.title


# --- Product Section ---
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=200)
    image = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return self.name

from django.db import models

class CallToAction(models.Model):
    title = models.CharField(max_length=200, default="Join Our New Session")
    subtitle = models.CharField(max_length=255, blank=True, default="Call To Enroll Your Child")
    phone = models.CharField(max_length=20, blank=True, default="91 9444069888")
    button_text = models.CharField(max_length=50, blank=True, default="Contact Us")
    button_link = models.CharField(max_length=255, blank=True, default="#")

    def __str__(self):
        return self.title




from django.db import models

class Footer(models.Model):
    site_name = models.CharField(max_length=200, default="Play&Learn")
    about_text = models.TextField(default="Play and Learn is a concept that combines education with fun and interactive activities.")
    details_info = models.TextField(help_text="Comma separated links, e.g., Our World, Our Story, Activities, Party Time, Gallery, Advisor, Donate")
    map_image = models.ImageField(upload_to='footer/', blank=True, null=True)
    map_url = models.URLField(blank=True, null=True)
    address = models.TextField()
    email1 = models.EmailField()
    email2 = models.EmailField()
    phone = models.CharField(max_length=20)
    copyright_text = models.CharField(max_length=255)

    def __str__(self):
        return "Footer Content"




  #  ......................... second page...................


# first
from django.db import models
class OurStory(models.Model):
    # English content
    title_en = models.CharField("Title (English)", max_length=200)
    subtitle_en = models.TextField("Subtitle / Content (English)", blank=True)
    image_en = models.ImageField("Image (English)", upload_to="ourstory/", blank=True, null=True)

    # Tamil content
    title_ta = models.CharField("Title (Tamil)", max_length=200, blank=True)
    subtitle_ta = models.TextField("Subtitle / Content (Tamil)", blank=True)
    image_ta = models.ImageField("Image (Tamil)", upload_to="ourstory/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title_en

# second

from django.db import models
class ContentSection(models.Model):
    heading = models.CharField(max_length=200)
    subcontent = models.TextField()
    image = models.ImageField(upload_to='content_images/')

    def __str__(self):
        return self.heading


# ,,,,,,,,,,,,,,,,,,,,/thid

from django.db import models
class TeamMember(models.Model):
    name = models.CharField("Full Name", max_length=200)
    designation = models.CharField("Designation", max_length=200)
    description = models.TextField("Description / Details", blank=True)
    image = models.ImageField("Profile Image", upload_to="team_members/", blank=True, null=True)

    def __str__(self):
        return self.name

#..................../// fourth


from django.db import models
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="products/", blank=True, null=True)

    def __str__(self):
        return self.name


#..................../// fifth

from django.db import models
class PartyTime(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="partytime/", blank=True, null=True)

    def __str__(self):
        return self.title

#..................../// sixth

from django.db import models
class PartyTime(models.Model):
    title = models.CharField("Event Title", max_length=200)
    subtitle = models.TextField("Description / Subcontent", blank=True)
    right_image = models.ImageField(
        "Right Side Image", upload_to="partytime/images/", blank=True, null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

#..................../// seven

from django.db import models
class PartyContainer(models.Model):
    name = models.CharField("Image Name", max_length=200)
    image = models.ImageField("Image", upload_to="party_container/")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Party Container"
        verbose_name_plural = "Party Containers"

    def __str__(self):
        return self.name


#..................../// eight


from django.db import models
class KuralQuote(models.Model):
    # Tamil Section
    kural_ta = models.TextField("Kural (Tamil)", blank=True)
    writer_ta = models.CharField("Writer Name (Tamil)", max_length=100, blank=True)
    # English Section
    kural_en = models.TextField("Kural (English)", blank=True)
    writer_en = models.CharField("Writer Name (English)", max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kural Quote"
        verbose_name_plural = "Kural Quotes"

    def __str__(self):
        return f"{self.writer_ta or self.writer_en}"

#..................../// nine

from django.db import models
class PartyIntro(models.Model):
    quote = models.CharField("Main Quote", max_length=300)
    description = models.TextField("Description Paragraph 1")
    sub_description = models.TextField("Description Paragraph 2", blank=True, null=True)
    point1 = models.CharField("Point 1", max_length=300, blank=True, null=True)
    point2 = models.CharField("Point 2", max_length=300, blank=True, null=True)
    point3 = models.CharField("Point 3", max_length=300, blank=True, null=True)
    image = models.ImageField("Right Side Image", upload_to="party_intro/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.quote[:50]

#..................../// ten

class GalleryImage(models.Model):
    title = models.CharField("Image Title", max_length=150, blank=True, null=True)
    image = models.ImageField("Gallery Image", upload_to="gallery/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Image {self.id}"

#..................../// 11

from django.db import models
class ViewParty(models.Model):
    # Main fields
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)

    # Left side
    left_video = models.FileField(upload_to='viewparty/videos/', blank=True, null=True)
    left_content = models.TextField(blank=True)

    # Right side
    right_content = models.TextField(blank=True)
    right_subcontent = models.TextField(blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


#..................../// 12

from django.db import models
class PerfectSection(models.Model):
    title = models.CharField(max_length=200, blank=True)
    subtitle = models.TextField(blank=True)
    video = models.FileField(upload_to='perfectsection/videos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title or f"PerfectSection {self.id}"


class PerfectContainer(models.Model):
    section = models.ForeignKey(PerfectSection, related_name='containers', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='perfectsection/', blank=True, null=True)
    content = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)  

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.content[:50] or f"Container {self.id}"



#..................../// 13

from django.db import models
class AdvisorSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Advisor(models.Model):
    section = models.ForeignKey(AdvisorSection, on_delete=models.CASCADE, related_name='advisors')
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='advisor/', blank=True, null=True)

    def __str__(self):
        return self.name


#..................../// 14


from django.db import models
class ScienceBulb(models.Model):
    name = models.CharField(max_length=200)
    subname = models.CharField(max_length=200, blank=True, null=True)
    
    tamil_content = models.TextField(blank=True, null=True)
    english_content = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

#..................../// 15

from django.db import models
class PageFoundSection(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True)
    subtitle = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or "PageFound Section"


class PageFoundContainer(models.Model):
    section = models.ForeignKey(PageFoundSection, on_delete=models.CASCADE, related_name='containers')
    image = models.ImageField(upload_to='pagefound/')
    name = models.CharField(max_length=100)
    subcontent = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

#..................../// 16


from django.db import models
class AdviceTalk(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to='advicetalk/')
    left_content = models.TextField(blank=True, null=True)   
    right_content = models.TextField(blank=True, null=True) 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title or "AdviceTalk Section"

#..................../// 17

from django.db import models
class ExpenseTracker(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class ExpenseContainer(models.Model):
    expense_section = models.ForeignKey(ExpenseTracker, on_delete=models.CASCADE, related_name='containers')
    image = models.ImageField(upload_to='expense/images/')
    content = models.TextField(blank=True)

    def __str__(self):
        return f"{self.expense_section.title} - {self.id}"

#..................../// 18

from django.db import models
class ServiceSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class ServiceContainer(models.Model):
    service_section = models.ForeignKey(ServiceSection, on_delete=models.CASCADE, related_name='containers')
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='service/images/')
    subcontent1 = models.TextField(blank=True)
    subcontent2 = models.TextField(blank=True)
    subcontent3 = models.TextField(blank=True)

    def __str__(self):
        return f"{self.service_section.title} - {self.name}"
