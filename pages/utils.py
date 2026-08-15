import qrcode
from io import BytesIO
from django.core.files.base import ContentFile
from django.urls import reverse
from django.conf import settings

def generate_qr_code(finalist):
    # Build the absolute URL for the finalist's page
    base_url = getattr(settings, 'SITE_URL', 'http://127.0.0.1:8000')
    url = base_url + reverse('finalist_detail', args=[finalist.slug])

    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buffer = BytesIO()
    img.save(buffer, format='PNG')
    filename = f'qr_{finalist.slug}.png'

    finalist.qr_code.save(filename, ContentFile(buffer.getvalue()), save=False)