import pytesseract
import pdf2image
import os
import numpy as np
from skimage import io
from skimage.color import rgb2gray
from skimage.transform import rotate
from deskew import determine_skew
from PIL import Image
import time
import pandas as pd
import glob


def parse_page_range(page_range_str):
    """
    Parse page range string into list of page numbers.

    Args:
        page_range_str: String like "0,1-10,20" or "all"

    Returns:
        List of page numbers (0-indexed) or None for all pages
    """
    if not page_range_str or page_range_str.lower() == "all":
        return None

    pages = set()
    parts = page_range_str.split(',')

    for part in parts:
        part = part.strip()
        if '-' in part:
            start, end = part.split('-')
            pages.update(range(int(start), int(end) + 1))
        else:
            pages.add(int(part))

    return sorted(list(pages))


def deskew_image(image):
    """
    Straighten skewed image for better OCR accuracy.

    Args:
        image: PIL Image object

    Returns:
        Deskewed PIL Image
    """
    # Convert PIL Image to numpy array
    image_array = np.array(image)

    # Convert to grayscale
    grayscale = rgb2gray(image_array)

    # Determine skew angle
    angle = determine_skew(grayscale)

    # Rotate image to correct skew
    rotated = rotate(image_array, angle, resize=True) * 255

    # Convert back to PIL Image
    return Image.fromarray(rotated.astype(np.uint8))


def pdf_to_text_with_confidence(pdf_path, output_path, page_range="all", poppler_path=None):
    """
    Convert PDF to text file using OCR with deskew support and confidence scores.

    Args:
        pdf_path: Path to input PDF file
        output_path: Path to save text file
        page_range: String specifying pages to process (e.g., "0,1-10,20" or "all")
        poppler_path: Path to poppler binaries (Windows only)

    Returns:
        Path to created text file
    """
    # Parse page range
    selected_pages = parse_page_range(page_range)

    # Convert PDF to images
    images = pdf2image.convert_from_path(
        pdf_path,
        poppler_path=poppler_path or 'C:/Program Files/poppler-25.12.0/Library/bin'
    )

    # Filter images based on selected pages
    if selected_pages is not None:
        images = [img for idx, img in enumerate(images) if idx in selected_pages]
        page_numbers = selected_pages
    else:
        page_numbers = list(range(len(images)))

    # Extract text from selected pages with confidence
    full_text = []
    for img_idx, image in enumerate(images):
        actual_page_num = page_numbers[img_idx]

        # Deskew image before OCR
        deskewed_image = deskew_image(image)

        # Extract text with confidence data
        ocr_data = pytesseract.image_to_data(deskewed_image, lang='vie', output_type=pytesseract.Output.DICT)

        # Calculate average confidence for the page
        confidences = [int(conf) for conf in ocr_data['conf'] if int(conf) != -1]
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0

        # Build text with confidence info
        page_text = []
        for j in range(len(ocr_data['text'])):
            conf = int(ocr_data['conf'][j])
            text = ocr_data['text'][j]

            if conf != -1 and text.strip():  # Skip empty detections
                page_text.append(f"{text} [conf: {conf}%]")

        full_text.append(f"--- Page {actual_page_num} (Avg Confidence: {avg_confidence:.2f}%) ---\n")
        full_text.append(' '.join(page_text))
        full_text.append('\n')

    # Write to text file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(full_text))

    return output_path


def process_folder(input_folder, output_folder, page_range="all"):
    """
    Process all PDF files in a folder.

    Args:
        input_folder: Path to folder containing PDF files
        output_folder: Path to folder where text files will be saved
        page_range: String specifying pages to process (e.g., "0,1-10,20" or "all")
    """
    # Create output directory if not exists
    os.makedirs(output_folder, exist_ok=True)

    # Find all PDF files in the folder and subfolders
    pdf_files = glob.glob(os.path.join(input_folder, '**/*.pdf'), recursive=True)

    print(f"Found {len(pdf_files)} PDF files to process")

    total_start_time = time.time()

    for idx, pdf_path in enumerate(pdf_files, start=1):
        try:
            # Create relative path structure in output folder
            rel_path = os.path.relpath(pdf_path, input_folder)
            output_path = os.path.join(output_folder, rel_path.replace('.pdf', '.txt'))

            # Create subdirectories if needed
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            print(f"\n[{idx}/{len(pdf_files)}] Processing: {os.path.basename(pdf_path)}")

            start_time = time.time()
            result_path = pdf_to_text_with_confidence(pdf_path, output_path, page_range)
            elapsed_time = time.time() - start_time

            print(f"✓ Completed in {elapsed_time:.2f} seconds")
            print(f"  Output: {result_path}")

        except Exception as e:
            print(f"✗ Error processing {pdf_path}: {str(e)}")

    total_elapsed = time.time() - total_start_time
    print(f"\n{'='*50}")
    print(f"All files processed in {total_elapsed:.2f} seconds")


# Example usage
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR/tesseract.exe'

input_folder = '17B/17B/UBND tinh/1394/3543'
output_folder = 'D:/Golden Key OCR/Extracted File/17B/UBND tinh/1394/3543'

# Process all PDFs in folder with page range
process_folder(input_folder, output_folder, page_range="0-10")
