import english_dict
from xhtml2pdf import pisa
import os

def generate_pdf(html, pdf_path):
    with open(pdf_path, "w+b") as result_file:
        pisa_status = pisa.CreatePDF(html, dest=result_file)
    return pisa_status.err



def generate_html():
    ''' This function returns html code and for a page with sat of 10 english random words and their definitions. Based on this html_code function generates also output html_file'''
    english_dict.generate_table_html() #generate html code for table words - definition

    #Read the string
    with open('generated_table.txt', 'r') as f:
        table_content = f.read()
    with open('pageGenerator/pdf-temple.txt', 'r') as f:
        template_content = f.read()
    
    final_html = template_content.format(table_content = table_content)

    with open('pageGenerator/output.html', 'w', encoding='utf-8') as file:
        file.write(final_html)
    
    return final_html

def main():
    '''Step1: Generate html code -> Step2: generate pdf file and save it '''
    html = generate_html()
    pdf_fine_name = 'english_wordeset.pdf'
    pdf_directory = r'C:\MyPythonScripts\learn_en\pageGenerator\pdf'
    pdf_path = os.path.join(pdf_directory,pdf_fine_name)
    generate_pdf(html, pdf_path) 


main()