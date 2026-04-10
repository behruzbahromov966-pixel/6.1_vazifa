"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.http import HttpRequest, HttpResponse

def hello(request: HttpRequest):
    return HttpResponse("Hello")

def first_web(request: HttpRequest):
    return HttpResponse("""  <h1 style="text-align:center;">Mening Birinchi Saytim</h1>
    <hr>
    <h2>Bo‘limlar</h2>
    <p>Frontend, Backend va Database haqida o‘rganamiz.</p>
    <p>Pastki qism:</p>
    <small>© 2026 Behruz</small>""")

def tel(request: HttpRequest):
    return HttpResponse("<h1>Tel: +998 91 177 22 06</h1>")

def game(request: HttpRequest):
    return HttpResponse("""
    <h1>🎮 Ball Yig‘ish O‘yini</h1>
    <h2 id="score">Ball: 0</h2>
    <button onclick="addScore()" style="padding:15px; font-size:20px;">
        Bos!
    </button>
    <br><br>
    <button onclick="resetGame()">Qayta boshlash</button>
    <script>
        let score = 0;

        function addScore() {
            score++;
            document.getElementById("score").innerText = "Ball: " + score;
        }

        function resetGame() {
            score = 0;
            document.getElementById("score").innerText = "Ball: 0";
        }
    </script>""")

def manzil(request: HttpRequest):
    return HttpResponse("<h6>Manzil: Namangan viloyati Chust tumani G'ova qishlog'i</h6>")

def car(request: HttpRequest):
    return HttpResponse("""<canvas id="car" width="400" height="200"></canvas>
<script>
const canvas = document.getElementById("car");
const ctx = canvas.getContext("2d");
ctx.fillStyle = "blue";
ctx.fillRect(100, 80, 200, 50);
ctx.fillStyle = "lightblue";
ctx.fillRect(140, 50, 120, 40);
ctx.fillStyle = "white";
ctx.fillRect(150, 60, 40, 25);
ctx.fillRect(210, 60, 40, 25);
ctx.fillStyle = "black";
ctx.beginPath();
ctx.arc(140, 140, 20, 0, Math.PI * 2);
ctx.fill();
ctx.beginPath();
ctx.arc(260, 140, 20, 0, Math.PI * 2);
ctx.fill();
</script>""")
urlpatterns = [
    path('admin/', admin.site.urls),
    path("hello/", hello),
    path("first/", first_web),
    path("tel/", tel),
    path("game/", game),
    path("manzil/", manzil),
    path("car/", car)
]
