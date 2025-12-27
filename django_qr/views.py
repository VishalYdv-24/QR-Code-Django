from django.shortcuts import render
from .forms import QRCodeForm
import qrcode
import os
from django.conf import settings

def generate_qr(request):
    if request.method == "POST":
        form = QRCodeForm(request.POST)
        if form.is_valid():
            res_name = form.cleaned_data['restaurant_name']
            url = form.cleaned_data['url']
            
            # Generate QR Code
            qr = qrcode.make(url)
            filename = res_name.replace(" ","_").lower() + "_menu.png"
            filepath = os.path.join(settings.MEDIA_ROOT,filename) # media/gold_coin_restaurant_menu.png
            print(qr)
            qr.save(filepath)

            qr_url = os.path.join(settings.MEDIA_URL,filename)
            context ={
                'res_name' : res_name,
                'qr_url' : qr_url,
                'filename' : filename,
            }
            return render(request,'qr_result.html',context)
    else:
        form = QRCodeForm()
        context = {
            'form':form
        }
        return render(request,'generate_qr.html',context)