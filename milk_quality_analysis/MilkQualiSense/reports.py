from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import qrcode
import os
import datetime
import tempfile

def generate_report(data_dict, test_result, batch_id, base_url="http://localhost:5000"):
    """
    Generates a PDF report for the given test result.
    Returns the path to the temporary PDF file.
    """
    
    # Create temp file
    fd, path = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    
    c = canvas.Canvas(path, pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width/2, height - 1*inch, "MilkQualiSense Quality Certificate")
    
    c.setFont("Helvetica", 12)
    c.drawCentredString(width/2, height - 1.3*inch, "Advanced AI-Powered Analysis Lab")
    
    # Line
    c.line(1*inch, height - 1.5*inch, width - 1*inch, height - 1.5*inch)
    
    # Details
    y = height - 2.5*inch
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y, "Batch Information")
    y -= 0.3*inch
    
    c.setFont("Helvetica", 12)
    c.drawString(1*inch, y, f"Batch ID: {batch_id}")
    y -= 0.25*inch
    c.drawString(1*inch, y, f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    y -= 0.5*inch
    
    # Test Parameters
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, y, "Test Parameters")
    y -= 0.3*inch
    c.setFont("Helvetica", 12)
    
    for key, value in data_dict.items():
        c.drawString(1*inch, y, f"{key}: {value}")
        y -= 0.25*inch
        
    y -= 0.5*inch
    
    # Result
    c.setFont("Helvetica-Bold", 18)
    c.drawString(1*inch, y, f"Consolidated Grade: {test_result}")
    
    # QR Code
    # Generate QR with URL
    # Clean base_url to avoid double slashes if any
    base_url = base_url.rstrip('/')
    verify_url = f"{base_url}/verify/{batch_id}?q={test_result}&a={data_dict.get('adulteration_result', 'Unknown')}"
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(verify_url)
    qr.make(fit=True)
    
    qr_img = qr.make_image(fill_color="black", back_color="white")
    
    qr_path = "temp_qr.png"
    qr_img.save(qr_path)
    
    # Draw QR
    c.drawImage(qr_path, width - 3*inch, height - 4*inch, width=2*inch, height=2*inch)
    os.remove(qr_path)
    
    # Footer
    c.setFont("Helvetica-Oblique", 10)
    c.drawCentredString(width/2, 1*inch, "This is a computer generated report and requires no signature.")
    
    c.save()
    return path
