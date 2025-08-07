from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from app import views




urlpatterns = [
    path("login/", views.login_view),
    path("pressadd/",views.pressadd),
    path("presslist/",views.presslist),
    path("pressupdate/",views.pressupdate),
    path("pressdelete/",views.pressdelete),
    path("presssearch/",views.presssearch),
    path("bookadd/",views.bookadd),
    path("booklist/",views.booklist),
    path("bookupdate/",views.bookupdate),
    path("booksearch/",views.booksearch),
    path("bookdelete/",views.bookdelete),
    path("booktypelist/",views.booktypelist),
    path("booktypeadd/",views.booktypeadd),
    path("booktypedelete",views.booktypedelete),
    path("booktypeupdate/",views.booktypeupdate),
    path("booktypesearch/",views.booktypesearch)

]
