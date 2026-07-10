from django.db import models


# Create your models here.
class User(models.Model):
    # Menggunakan ide_user sebagai primary key sesuai dengan fungsi redirect di views.py kamu
    ide_user = models.AutoField(primary_key=True) 
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class profil(models.Model):
    nama = models.CharField(max_length=100)
    nik = models.CharField(max_length=12)
    judul_buku = models.CharField(max_length=100)
    tglpinjam = models.DateField(auto_now_add=True)
    tglkembali = models.DateField()

class Leads(models.Model):
    nama = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    sumber_iklan = models.CharField(max_length=50, help_text="Contoh: Instagram, TikTok, Google Ads")
    tanggal_masuk = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama} ({self.email})"