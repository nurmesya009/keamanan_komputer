from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login 
from django.contrib.auth.models import User
from django.db import connection
from django.http import HttpResponse
from .models import Leads, User

#Login tidak aman
def tidakaman(request):
    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")

        query_teks = f"SELECT * FROM data_user WHERE username='admin' --' AND password='''"
        #' OR '1'='1'

        with connection.cursor() as cursor:
            cursor.execute(query_teks)
            user = cursor.fetchone()

        if user:
            return redirect('leadslemah')
        else:
            return HttpResponse('Login Gagal')

    return render(request, "login.html")

def logout_aman(request):
    request.session.flush()
    return redirect("aman")

# LOGOUT TIDAK AMAN

def logout_tidakAman(request):
    request.session.flush()
    return redirect('/tidak-aman/')

#Login aman
def login_aman(request):
    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")

        print("\n=== [DEBUG LOGIN AMAN] ===")
        print(f"1. Input dari Browser  -> Username: '{username}', Password: '{password}'")
        
        # Ambil semua data yang ada di database kamu saat ini
        semua_user = list(User.objects.all().values())
        print(f"2. Isi Database Kamu  -> {semua_user}")
        # =============================================

        user = User.objects.filter(username=username, password=password).first()
        print(f"3. Hasil Pencarian    -> {user}")
        print("=============================\n")

        if user:
            return redirect("leadskuat")
        else:
            return HttpResponse('Login Gagal')
    return render(request, "login.html")

def pencahrian_leads_lemah(request):
    query = request.GET.get('q', '').strip()

    if query:
        query_teks = f"SELECT * FROM data_leads WHERE email LIKE '%{query}%'"
        with connection.cursor() as cursor:
            cursor.execute(query_teks)
            hasil = cursor.fetchall()
    else:
        hasil = Leads.objects.all()

    return render(request, 'leadslemah.html', {'hasil': hasil})

def pencahrian_leads_kuat(request):
    query = request.GET.get('q', '').strip()

    if query:
        hasil = Leads.objects.filter(email__icontains=query)
    else:
        hasil = Leads.objects.all()

    return render(request, 'leadskuat.html', {'hasil': hasil})

def promo_lemah(request):
    testimoni_palsu_hacker = "Diskon 50%! <script>alert('Halaman ini telah diretas oleh kompetitor!');</script>"
    return render(request, 'promolemah.html', {'konten_promo': testimoni_palsu_hacker})


def promo_kuat(request):
    testimoni_palsu_hacker = "Diskon 50%! <script>alert('Halaman ini telah diretas kompetitor!');</script>"
    return render(request, 'promokuat.html', {'konten_promo': testimoni_palsu_hacker})