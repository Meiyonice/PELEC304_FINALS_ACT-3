"""
URL configuration for ecommerce_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Art Supplies | E-commerce API</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: #f5f3ee;
                color: #26352b;
                min-height: 100vh;
                display: flex;
                flex-direction: column;
            }

            header {
                padding: 24px 8%;
                background: #ffffff;
                border-bottom: 1px solid #e5e2d9;
            }

            .logo {
                font-size: 20px;
                font-weight: bold;
                color: #31543b;
            }

            .hero {
                flex: 1;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 70px 20px;
                text-align: center;
            }

            .content {
                max-width: 700px;
            }

            .tag {
                display: inline-block;
                background: #e2eadf;
                color: #426449;
                padding: 8px 16px;
                border-radius: 30px;
                font-size: 13px;
                margin-bottom: 24px;
            }

            h1 {
                font-size: 48px;
                line-height: 1.2;
                margin-bottom: 20px;
            }

            h1 span {
                color: #557b5c;
                display: block;
            }

            .description {
                color: #6b756d;
                font-size: 16px;
                line-height: 1.8;
                margin-bottom: 32px;
            }

            .buttons {
                display: flex;
                justify-content: center;
            }

            .button {
                display: inline-block;
                padding: 14px 24px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: bold;
                transition: 0.2s;
            }

            .primary {
                background: #31543b;
                color: white;
            }

            .primary:hover {
                background: #243f2c;
            }

            footer {
                min-height: 70px;
                background: #ffffff;
                border-top: 1px solid #e5e2d9;
            }

            @media (max-width: 600px) {
                h1 {
                    font-size: 36px;
                }

                .hero {
                    padding: 50px 20px;
                }
            }
        </style>
    </head>

    <body>

        <header>
            <div class="logo">Art Supplies API</div>
        </header>

        <main class="hero">
            <div class="content">
                <div class="tag">DJANGO REST FRAMEWORK PROJECT</div>

                <h1>
                    Welcome to the
                    <span>Art Supplies E-commerce API.</span>
                </h1>

                <p class="description">
                    Explore a collection of art materials and creative
                    essentials through our product API.
                </p>

                <div class="buttons">
                    <a href="/api/products/" class="button primary">
                        Explore Products
                    </a>
                </div>
            </div>
        </main>

        <footer></footer>

    </body>
    </html>
    """)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('products.urls')),
    path('', home, name='home'),
]
