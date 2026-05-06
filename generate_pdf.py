import english_dict


def main():
    english_dict.generate_table_html() #generate html code for table words - definition

    #Read the string
    with open('generated_table.txt', 'r') as f:
        table_content = f.read()
    with open('pageGenerator/pdf-temple.txt', 'r') as f:
        template_content = f.read()
    
    final_html = template_content.format(table_content = table_content)

    with open('pageGenerator/output.html', 'w', encoding='utf-8') as file:
        file.write(final_html)

    
main()