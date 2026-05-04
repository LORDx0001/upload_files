import requests
from django.shortcuts import render
from django.conf import settings
from django.contrib import messages

def upload_file(request):
    if request.method == 'POST' and request.FILES.get('file'):
        uploaded_file = request.FILES['file']
        
        # Telegram API details
        token = settings.TELEGRAM_BOT_TOKEN
        chat_id = settings.TELEGRAM_CHAT_ID
        
        if not token or not chat_id or 'your_' in token:
            messages.error(request, "Telegram credentials are not configured in .env!")
            return render(request, 'uploader/upload.html')

        url = f"https://api.telegram.org/bot{token}/sendDocument"
        
        try:
            files = {'document': (uploaded_file.name, uploaded_file)}
            data = {'chat_id': chat_id, 'caption': f"New file upload: {uploaded_file.name}"}
            
            response = requests.post(url, data=data, files=files)
            
            if response.status_code == 200:
                messages.success(request, f"File '{uploaded_file.name}' sent to Telegram successfully!")
            else:
                messages.error(request, f"Failed to send file. Telegram API error: {response.text}")
                
        except Exception as e:
            messages.error(request, f"An error occurred: {str(e)}")
            
        return render(request, 'uploader/upload.html')

    return render(request, 'uploader/upload.html')
