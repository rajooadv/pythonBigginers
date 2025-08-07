import PyPDF2
import os

def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF file and returns it as a string.
    
    Args:
        pdf_path (str): Path to the PDF file
        
    Returns:
        str: Extracted text from the PDF
    """
    text = ""
    
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            
            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                text += page.extract_text()
                
    except Exception as e:
        print(f"Error reading PDF file: {e}")
        return None
    
    return text

def save_text_to_file(text, output_path):
    """
    Saves extracted text to a file.
    
    Args:
        text (str): Text to save
        output_path (str): Path to save the text file
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            file.write(text)
        print(f"Text successfully saved to {output_path}")
    except Exception as e:
        print(f"Error saving text file: {e}")

def main():
    print("PDF Text Extractor")
    print("------------------")
    
    # Get PDF file path
    pdf_path = input("Enter the path to your PDF file: ").strip()
    
    # Verify file exists
    if not os.path.exists(pdf_path):
        print("Error: File not found!")
        return
    
    # Extract text
    extracted_text = extract_text_from_pdf(pdf_path)
    
    if extracted_text:
        # Create output filename
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_path = f"{base_name}_extracted.txt"
        
        # Save to file
        save_text_to_file(extracted_text, output_path)
        
        # Option to display text
        display = input("Would you like to display the extracted text? (y/n): ").lower()
        if display == 'y':
            print("\nExtracted Text:")
            print("--------------")
            print(extracted_text[:2000] + "...")  # Show first 2000 chars to avoid flooding console

if __name__ == "__main__":
    main()