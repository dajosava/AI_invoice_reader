import xmltodict


class XmlReader:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_xml(self):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error leyendo XML: {e}")
            return ""

    def extract_data(self, content):
        try:
            data_dict = xmltodict.parse(content)
            # Accede a la sección de productos
            factura = data_dict.get('FacturaElectronica', {})
            detalle_servicio = factura.get('DetalleServicio', {})
            lineas = detalle_servicio.get('LineaDetalle', [])
            if not isinstance(lineas, list):
                lineas = [lineas]
            productos = []
            for linea in lineas:
                productos.append({
                    'numero_linea': linea.get('NumeroLinea'),
                    'codigo': linea.get('Codigo'),
                    'codigo_comercial': linea.get('CodigoComercial', {}).get('Codigo'),
                    'cantidad': linea.get('Cantidad'),
                    'unidad_medida': linea.get('UnidadMedida'),
                    'descripcion': linea.get('Detalle'),
                    'precio_unitario': linea.get('PrecioUnitario'),
                    'precio_total': linea.get('MontoTotalLinea')
                })
            return productos
        except Exception as e:
            print(f"Error procesando XML: {e}")
            return []