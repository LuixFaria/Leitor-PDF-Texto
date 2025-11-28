import PyPDF2
import os

arquivo = os.path.join(os.path.dirname(__file__), 'cardapio_pedacinho_do_ceu.pdf')

with open(arquivo, "rb") as pdf_file:
    leitor = PyPDF2.PdfReader(pdf_file)
    texto = ""
    
    for pagina in leitor.pages:
        texto += pagina.extract_text() + "\n"

print(texto)
