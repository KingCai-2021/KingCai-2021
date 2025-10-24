import os
import io
from pypdf import PdfReader, PdfWriter, PdfMerger
from PIL import Image
import img2pdf
import pypdfium2 as pdfium
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

class PDFOperations:
    @staticmethod
    def merge_pdfs(pdf_files, output_path):
        """Merge multiple PDF files into one"""
        merger = PdfMerger()
        try:
            for pdf_file in pdf_files:
                merger.append(pdf_file)
            merger.write(output_path)
            merger.close()
            return True
        except Exception as e:
            print(f"Error merging PDFs: {e}")
            return False

    @staticmethod
    def split_pdf(input_path, output_folder, pages_per_split=1):
        """Split a PDF into multiple files"""
        try:
            reader = PdfReader(input_path)
            total_pages = len(reader.pages)
            output_files = []
            
            for i in range(0, total_pages, pages_per_split):
                writer = PdfWriter()
                end_page = min(i + pages_per_split, total_pages)
                
                for page_num in range(i, end_page):
                    writer.add_page(reader.pages[page_num])
                
                output_filename = f"split_{i+1}_{end_page}.pdf"
                output_path = os.path.join(output_folder, output_filename)
                
                with open(output_path, 'wb') as output_file:
                    writer.write(output_file)
                
                output_files.append(output_filename)
            
            return output_files
        except Exception as e:
            print(f"Error splitting PDF: {e}")
            return None

    @staticmethod
    def extract_pages(input_path, output_path, page_numbers):
        """Extract specific pages from a PDF"""
        try:
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page_num in page_numbers:
                if 0 <= page_num < len(reader.pages):
                    writer.add_page(reader.pages[page_num])
            
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return True
        except Exception as e:
            print(f"Error extracting pages: {e}")
            return False

    @staticmethod
    def rotate_pdf(input_path, output_path, rotation_angle):
        """Rotate all pages in a PDF"""
        try:
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page in reader.pages:
                page.rotate(rotation_angle)
                writer.add_page(page)
            
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return True
        except Exception as e:
            print(f"Error rotating PDF: {e}")
            return False

    @staticmethod
    def compress_pdf(input_path, output_path):
        """Compress a PDF by reducing image quality"""
        try:
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            # Compress using pypdf's compression features
            for page in writer.pages:
                page.compress_content_streams()
            
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return True
        except Exception as e:
            print(f"Error compressing PDF: {e}")
            return False

    @staticmethod
    def pdf_to_images(input_path, output_folder, dpi=150):
        """Convert PDF pages to images"""
        try:
            pdf = pdfium.PdfDocument(input_path)
            output_files = []
            
            for page_num in range(len(pdf)):
                page = pdf[page_num]
                bitmap = page.render(scale=dpi/72)
                pil_image = bitmap.to_pil()
                
                output_filename = f"page_{page_num + 1}.png"
                output_path = os.path.join(output_folder, output_filename)
                pil_image.save(output_path, format='PNG')
                output_files.append(output_filename)
            
            return output_files
        except Exception as e:
            print(f"Error converting PDF to images: {e}")
            return None

    @staticmethod
    def images_to_pdf(image_paths, output_path):
        """Convert multiple images to a PDF"""
        try:
            # Convert images to RGB if needed
            converted_images = []
            for img_path in image_paths:
                img = Image.open(img_path)
                if img.mode in ('RGBA', 'LA', 'P'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                    img = background
                elif img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Save to temporary file
                temp_path = img_path + '_temp.jpg'
                img.save(temp_path, 'JPEG')
                converted_images.append(temp_path)
            
            # Create PDF from images
            with open(output_path, 'wb') as f:
                f.write(img2pdf.convert(converted_images))
            
            # Clean up temporary files
            for temp_path in converted_images:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
            
            return True
        except Exception as e:
            print(f"Error converting images to PDF: {e}")
            return False

    @staticmethod
    def add_watermark(input_path, output_path, watermark_text, opacity=0.3):
        """Add a text watermark to a PDF"""
        try:
            from reportlab.pdfgen import canvas
            from reportlab.lib.pagesizes import letter
            from pypdf import PdfReader, PdfWriter
            import io
            
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page_num, page in enumerate(reader.pages):
                # Get page dimensions
                page_width = float(page.mediabox.width)
                page_height = float(page.mediabox.height)
                
                # Create watermark
                packet = io.BytesIO()
                can = canvas.Canvas(packet, pagesize=(page_width, page_height))
                can.setFillColorRGB(0.5, 0.5, 0.5, alpha=opacity)
                can.setFont("Helvetica", 40)
                can.saveState()
                can.translate(page_width/2, page_height/2)
                can.rotate(45)
                can.drawCentredString(0, 0, watermark_text)
                can.restoreState()
                can.save()
                
                # Merge watermark with page
                packet.seek(0)
                watermark_pdf = PdfReader(packet)
                page.merge_page(watermark_pdf.pages[0])
                writer.add_page(page)
            
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return True
        except Exception as e:
            print(f"Error adding watermark: {e}")
            return False

    @staticmethod
    def encrypt_pdf(input_path, output_path, user_password, owner_password=None):
        """Encrypt a PDF with password protection"""
        try:
            reader = PdfReader(input_path)
            writer = PdfWriter()
            
            for page in reader.pages:
                writer.add_page(page)
            
            writer.encrypt(user_password, owner_password or user_password)
            
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return True
        except Exception as e:
            print(f"Error encrypting PDF: {e}")
            return False

    @staticmethod
    def decrypt_pdf(input_path, output_path, password):
        """Remove password protection from a PDF"""
        try:
            reader = PdfReader(input_path)
            
            if reader.is_encrypted:
                reader.decrypt(password)
            
            writer = PdfWriter()
            for page in reader.pages:
                writer.add_page(page)
            
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            return True
        except Exception as e:
            print(f"Error decrypting PDF: {e}")
            return False

    @staticmethod
    def get_pdf_info(input_path):
        """Get information about a PDF file"""
        try:
            reader = PdfReader(input_path)
            info = {
                'pages': len(reader.pages),
                'encrypted': reader.is_encrypted,
                'metadata': reader.metadata
            }
            return info
        except Exception as e:
            print(f"Error getting PDF info: {e}")
            return None
