function printSingle(btn) {
    // Find the parent card
    const card = btn.closest('.qr-card');
    if (!card) return;

    // Extract content
    const img = card.querySelector('img');
    const name = card.querySelector('.name').innerText;
    const unit = card.querySelector('.unit').innerText;
    const imgSrc = img ? img.src : '';

    // Build printable HTML
    const printWindow = window.open('', '_blank', 'width=400,height=500');
    printWindow.document.write(`
        <!DOCTYPE html>
        <html>
        <head>
            <title>Print QR Code</title>
            <style>
                body {
                    font-family: 'Inter', sans-serif;
                    text-align: center;
                    padding: 20px;
                }
                .qr-container {
                    max-width: 300px;
                    margin: 0 auto;
                    border: 1px solid #ddd;
                    padding: 20px;
                    border-radius: 10px;
                }
                img {
                    width: 200px;
                    height: 200px;
                    object-fit: contain;
                    margin: 0 auto 15px;
                    display: block;
                }
                .name {
                    font-size: 1.2rem;
                    font-weight: 600;
                    margin-bottom: 5px;
                }
                .unit {
                    font-size: 0.9rem;
                    color: #636e72;
                    letter-spacing: 1px;
                    text-transform: uppercase;
                }
            </style>
        </head>
        <body>
            <div class="qr-container">
                ${imgSrc ? `<img src="${imgSrc}" alt="QR Code">` : ''}
                <div class="name">${name}</div>
                <div class="unit">${unit}</div>
            </div>
            <script>
                window.onload = function() {
                    window.print();
                }
            <\/script>
        </body>
        </html>
    `);
    printWindow.document.close();
}