import pdfplumber


class PdfReader:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_pdf(self):
        try:
            with pdfplumber.open(self.file_path) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text() or ""
                return text
        except Exception as e:
            print(f"Error leyendo PDF: {e}")
            return ""

    def extract_data(self, content):
        # Aquí puedes agregar lógica para extraer datos específicos del texto
        return content  # Por ahora retorna el texto completo