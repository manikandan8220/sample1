from django.contrib import admin
from .models import (
    NavbarConfig, NavItem, CarouselItem, EducationSection, Product,
    CallToAction, Footer
)

# =========================
# Navbar Configuration
# =========================
class NavItemInline(admin.TabularInline):
    """
    Inline for adding navbar menu items under NavbarConfig
    """
    model = NavItem
    extra = 1


@admin.register(NavbarConfig)
class NavbarConfigAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'logo', 'contact_btn_text', 'contact_btn_link')
    inlines = [NavItemInline]


# =========================
# Carousel Section
# =========================
@admin.register(CarouselItem)
class CarouselItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'heading', 'image')
    list_display_links = ('heading',)
    list_editable = ('order',)
    ordering = ('order',)


# =========================
# Education Section
# =========================
@admin.register(EducationSection)
class EducationSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'image')
    list_display_links = ('title',)


# =========================
# Product Section
# =========================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'image')
    search_fields = ('name',)


# =========================
# Call To Action Section
# =========================
@admin.register(CallToAction)
class CallToActionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'phone', 'button_text')


# =========================
# Footer Section
# =========================
@admin.register(Footer)
class FooterAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'phone', 'email1', 'email2')





 #  ......................... second page...................


# first
from django.contrib import admin
from .models import OurStory
@admin.register(OurStory)
class OurStoryAdmin(admin.ModelAdmin):
    list_display = ("title_en", "title_ta", "created_at")
    search_fields = ("title_en", "title_ta")

# second
from django.contrib import admin
from .models import ContentSection

@admin.register(ContentSection)
class ContentSectionAdmin(admin.ModelAdmin):
    list_display = ('heading', 'subcontent', 'image')


# third

from django.contrib import admin
from .models import TeamMember

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation')
    search_fields = ('name', 'designation')

# fourth

from django.contrib import admin
from .models import PartyTime

@admin.register(PartyTime)
class PartyTimeAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title", "subtitle")
    readonly_fields = ("created_at",)

    fieldsets = (
        ("Basic Information", {
            "fields": ("title", "subtitle")
        }),
        ("Image Section", {
            "fields": ("right_image",)
        }),
        ("Timestamps", {
            "fields": ("created_at",)
        }),
    )

#...... fifth

from django.contrib import admin
from .models import PartyContainer
@admin.register(PartyContainer)
class PartyContainerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name",)
    ordering = ("-created_at",)


#...... six

from django.contrib import admin
from .models import KuralQuote
@admin.register(KuralQuote)
class KuralQuoteAdmin(admin.ModelAdmin):
    list_display = ("writer_ta", "writer_en", "created_at")
    search_fields = ("kural_ta", "kural_en", "writer_ta", "writer_en")

#...... sven

from django.contrib import admin
from .models import PartyIntro
@admin.register(PartyIntro)
class PartyIntroAdmin(admin.ModelAdmin):
    list_display = ("quote", "created_at")
    search_fields = ("quote",)

#...... eight

from .models import GalleryImage
@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")

#...... nine

from django.contrib import admin
from .models import ViewParty

class ViewPartyAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'created_at')
    search_fields = ('title', 'subtitle', 'left_content', 'right_content')
    list_filter = ('created_at',)

admin.site.register(ViewParty, ViewPartyAdmin)



#...... ten

from django.contrib import admin
from .models import PerfectSection, PerfectContainer
class PerfectContainerInline(admin.TabularInline):
    model = PerfectContainer
    extra = 1
    fields = ('image', 'content', 'order')

class PerfectSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at')
    inlines = [PerfectContainerInline]

admin.site.register(PerfectSection, PerfectSectionAdmin)

#...... 11

from django.contrib import admin
from .models import AdvisorSection, Advisor
class AdvisorInline(admin.TabularInline):
    model = Advisor
    extra = 1  

class AdvisorSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'created_at')
    inlines = [AdvisorInline]
    search_fields = ('title', 'subtitle', 'advisors__name', 'advisors__designation')
    list_filter = ('created_at',)

admin.site.register(AdvisorSection, AdvisorSectionAdmin)


#...... 12

from django.contrib import admin
from .models import ScienceBulb
class ScienceBulbAdmin(admin.ModelAdmin):
    list_display = ('name', 'subname', 'created_at')
    search_fields = ('name', 'subname', 'tamil_content', 'english_content')
    list_filter = ('created_at',)

admin.site.register(ScienceBulb, ScienceBulbAdmin)

#...... 13

from django.contrib import admin
from .models import PageFoundSection, PageFoundContainer
class PageFoundContainerInline(admin.TabularInline):
    model = PageFoundContainer
    extra = 28  
    max_num = 28

class PageFoundSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'created_at')
    inlines = [PageFoundContainerInline]
    search_fields = ('title', 'subtitle', 'containers__name', 'containers__subcontent')
    list_filter = ('created_at',)

admin.site.register(PageFoundSection, PageFoundSectionAdmin)


#...... 14


from django.contrib import admin
from .models import AdviceTalk

class AdviceTalkAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'left_content', 'right_content')
    list_filter = ('created_at',)

admin.site.register(AdviceTalk, AdviceTalkAdmin)

#...... 15

from django.contrib import admin
from .models import ExpenseTracker, ExpenseContainer
class ExpenseContainerInline(admin.TabularInline):
    model = ExpenseContainer
    extra = 3 

@admin.register(ExpenseTracker)
class ExpenseTrackerAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'created_at')
    inlines = [ExpenseContainerInline]
    search_fields = ('title', 'subtitle')
    list_filter = ('created_at',)

#...... 16


from django.contrib import admin
from .models import ServiceSection, ServiceContainer
class ServiceContainerInline(admin.TabularInline):
    model = ServiceContainer
    extra = 3  

@admin.register(ServiceSection)
class ServiceSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'created_at')
    inlines = [ServiceContainerInline]
    search_fields = ('title', 'subtitle')
    list_filter = ('created_at',)
