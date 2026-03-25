import xml.etree.ElementTree as ET


#lectura del archivo XML

tree = ET.parse(r"C:\Users\pipe_\OneDrive\Desktop\inventario.xml")
root = tree.getroot()


#impresión de datos

for libro in root.findall('libro'):

    titulo = libro.find('titulo').text
    autor = libro.find('autor').text

    print(f" Titulo: {titulo}   Autor: {autor}")


