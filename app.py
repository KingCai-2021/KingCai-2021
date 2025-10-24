import os
import uuid
import shutil
from datetime import datetime, timedelta
from flask import Flask, render_template, request, send_file, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
from config import Config
from utils.pdf_operations import PDFOperations

app = Flask(__name__)
app.config.from_object(Config)
Config.init_app(app)

def allowed_file(filename, allowed_extensions=None):
    """Check if file has allowed extension"""
    if allowed_extensions is None:
        allowed_extensions = app.config['ALLOWED_EXTENSIONS']
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

def cleanup_old_files():
    """Remove files older than 1 hour"""
    try:
        current_time = datetime.now()
        for folder in [app.config['UPLOAD_FOLDER'], app.config['TEMP_FOLDER']]:
            for filename in os.listdir(folder):
                if filename == '.gitkeep':
                    continue
                filepath = os.path.join(folder, filename)
                if os.path.isfile(filepath):
                    file_time = datetime.fromtimestamp(os.path.getmtime(filepath))
                    if current_time - file_time > timedelta(hours=1):
                        os.remove(filepath)
                elif os.path.isdir(filepath):
                    dir_time = datetime.fromtimestamp(os.path.getmtime(filepath))
                    if current_time - dir_time > timedelta(hours=1):
                        shutil.rmtree(filepath)
    except Exception as e:
        print(f"Error cleaning up old files: {e}")

@app.before_request
def before_request():
    """Run cleanup before each request"""
    cleanup_old_files()

@app.route('/')
def index():
    """Home page with all tools"""
    return render_template('index.html')

@app.route('/merge')
def merge_page():
    """PDF merge tool page"""
    return render_template('merge.html')

@app.route('/split')
def split_page():
    """PDF split tool page"""
    return render_template('split.html')

@app.route('/compress')
def compress_page():
    """PDF compress tool page"""
    return render_template('compress.html')

@app.route('/pdf-to-image')
def pdf_to_image_page():
    """PDF to image conversion page"""
    return render_template('pdf_to_image.html')

@app.route('/image-to-pdf')
def image_to_pdf_page():
    """Image to PDF conversion page"""
    return render_template('image_to_pdf.html')

@app.route('/rotate')
def rotate_page():
    """PDF rotate tool page"""
    return render_template('rotate.html')

@app.route('/extract')
def extract_page():
    """PDF extract pages tool page"""
    return render_template('extract.html')

@app.route('/watermark')
def watermark_page():
    """PDF watermark tool page"""
    return render_template('watermark.html')

@app.route('/protect')
def protect_page():
    """PDF protect/encrypt tool page"""
    return render_template('protect.html')

@app.route('/unlock')
def unlock_page():
    """PDF unlock/decrypt tool page"""
    return render_template('unlock.html')

@app.route('/api/merge', methods=['POST'])
def api_merge():
    """API endpoint to merge PDFs"""
    try:
        if 'files[]' not in request.files:
            return jsonify({'error': 'No files uploaded'}), 400
        
        files = request.files.getlist('files[]')
        if len(files) < 2:
            return jsonify({'error': 'At least 2 files are required'}), 400
        
        # Save uploaded files
        temp_files = []
        for file in files:
            if file and allowed_file(file.filename, {'pdf'}):
                filename = secure_filename(file.filename)
                unique_filename = f"{uuid.uuid4()}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                temp_files.append(filepath)
        
        if len(temp_files) < 2:
            return jsonify({'error': 'Invalid PDF files'}), 400
        
        # Merge PDFs
        output_filename = f"merged_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.merge_pdfs(temp_files, output_path):
            # Clean up uploaded files
            for filepath in temp_files:
                os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename)
            })
        else:
            return jsonify({'error': 'Failed to merge PDFs'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/split', methods=['POST'])
def api_split():
    """API endpoint to split PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        pages_per_split = int(request.form.get('pages_per_split', 1))
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Create output folder
        output_folder_name = f"split_{uuid.uuid4()}"
        output_folder = os.path.join(app.config['TEMP_FOLDER'], output_folder_name)
        os.makedirs(output_folder, exist_ok=True)
        
        # Split PDF
        output_files = PDFOperations.split_pdf(filepath, output_folder, pages_per_split)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        if output_files:
            return jsonify({
                'success': True,
                'files': output_files,
                'download_url': url_for('download_folder', folder=output_folder_name)
            })
        else:
            return jsonify({'error': 'Failed to split PDF'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/compress', methods=['POST'])
def api_compress():
    """API endpoint to compress PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Compress PDF
        output_filename = f"compressed_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.compress_pdf(filepath, output_path):
            original_size = os.path.getsize(filepath)
            compressed_size = os.path.getsize(output_path)
            reduction = ((original_size - compressed_size) / original_size * 100) if original_size > 0 else 0
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename),
                'original_size': original_size,
                'compressed_size': compressed_size,
                'reduction': round(reduction, 2)
            })
        else:
            return jsonify({'error': 'Failed to compress PDF'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rotate', methods=['POST'])
def api_rotate():
    """API endpoint to rotate PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        rotation = int(request.form.get('rotation', 90))
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Rotate PDF
        output_filename = f"rotated_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.rotate_pdf(filepath, output_path, rotation):
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename)
            })
        else:
            return jsonify({'error': 'Failed to rotate PDF'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/extract', methods=['POST'])
def api_extract():
    """API endpoint to extract pages from PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        pages_str = request.form.get('pages', '')
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        # Parse page numbers (e.g., "1,3,5-7" -> [0,2,4,5,6])
        page_numbers = []
        for part in pages_str.split(','):
            part = part.strip()
            if '-' in part:
                start, end = map(int, part.split('-'))
                page_numbers.extend(range(start-1, end))
            elif part.isdigit():
                page_numbers.append(int(part) - 1)
        
        if not page_numbers:
            return jsonify({'error': 'No valid page numbers provided'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Extract pages
        output_filename = f"extracted_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.extract_pages(filepath, output_path, page_numbers):
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename)
            })
        else:
            return jsonify({'error': 'Failed to extract pages'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/pdf-to-image', methods=['POST'])
def api_pdf_to_image():
    """API endpoint to convert PDF to images"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        dpi = int(request.form.get('dpi', 150))
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Create output folder
        output_folder_name = f"images_{uuid.uuid4()}"
        output_folder = os.path.join(app.config['TEMP_FOLDER'], output_folder_name)
        os.makedirs(output_folder, exist_ok=True)
        
        # Convert to images
        output_files = PDFOperations.pdf_to_images(filepath, output_folder, dpi)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        if output_files:
            return jsonify({
                'success': True,
                'files': output_files,
                'download_url': url_for('download_folder', folder=output_folder_name)
            })
        else:
            return jsonify({'error': 'Failed to convert PDF to images'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/image-to-pdf', methods=['POST'])
def api_image_to_pdf():
    """API endpoint to convert images to PDF"""
    try:
        if 'files[]' not in request.files:
            return jsonify({'error': 'No files uploaded'}), 400
        
        files = request.files.getlist('files[]')
        if len(files) < 1:
            return jsonify({'error': 'At least 1 image is required'}), 400
        
        # Save uploaded files
        temp_files = []
        for file in files:
            if file and allowed_file(file.filename, {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}):
                filename = secure_filename(file.filename)
                unique_filename = f"{uuid.uuid4()}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(filepath)
                temp_files.append(filepath)
        
        if len(temp_files) < 1:
            return jsonify({'error': 'No valid image files'}), 400
        
        # Convert to PDF
        output_filename = f"images_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.images_to_pdf(temp_files, output_path):
            # Clean up uploaded files
            for filepath in temp_files:
                os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename)
            })
        else:
            return jsonify({'error': 'Failed to convert images to PDF'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/watermark', methods=['POST'])
def api_watermark():
    """API endpoint to add watermark to PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        watermark_text = request.form.get('text', 'WATERMARK')
        opacity = float(request.form.get('opacity', 0.3))
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Add watermark
        output_filename = f"watermarked_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.add_watermark(filepath, output_path, watermark_text, opacity):
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename)
            })
        else:
            return jsonify({'error': 'Failed to add watermark'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/protect', methods=['POST'])
def api_protect():
    """API endpoint to protect/encrypt PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        password = request.form.get('password', '')
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Encrypt PDF
        output_filename = f"protected_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.encrypt_pdf(filepath, output_path, password):
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename)
            })
        else:
            return jsonify({'error': 'Failed to protect PDF'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/unlock', methods=['POST'])
def api_unlock():
    """API endpoint to unlock/decrypt PDF"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        password = request.form.get('password', '')
        
        if not file or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF file'}), 400
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(filepath)
        
        # Decrypt PDF
        output_filename = f"unlocked_{uuid.uuid4()}.pdf"
        output_path = os.path.join(app.config['TEMP_FOLDER'], output_filename)
        
        if PDFOperations.decrypt_pdf(filepath, output_path, password):
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'download_url': url_for('download_file', filename=output_filename)
            })
        else:
            return jsonify({'error': 'Failed to unlock PDF. Check password.'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Download a processed file"""
    try:
        filepath = os.path.join(app.config['TEMP_FOLDER'], filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True, download_name=filename)
        else:
            return "File not found", 404
    except Exception as e:
        return str(e), 500

@app.route('/download/folder/<folder>')
def download_folder(folder):
    """Download a folder as a zip file"""
    try:
        folder_path = os.path.join(app.config['TEMP_FOLDER'], folder)
        if os.path.exists(folder_path) and os.path.isdir(folder_path):
            # Create zip file
            zip_filename = f"{folder}.zip"
            zip_path = os.path.join(app.config['TEMP_FOLDER'], zip_filename)
            shutil.make_archive(zip_path.replace('.zip', ''), 'zip', folder_path)
            
            return send_file(zip_path, as_attachment=True, download_name=zip_filename)
        else:
            return "Folder not found", 404
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    # For development
    app.run(host='0.0.0.0', port=5000, debug=True)
