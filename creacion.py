import xml.etree.ElementTree as ET

#creacion del elemento raiz
root=ET.Element("libros")


#creacion de subelementos
libro1 = ET.SubElement(root,"libro")
#añadir atributo
libro1.set("id","1")
titulo1 = ET.SubElement(libro1,"titulo")
titulo1.text="Meditaciones"
autor1 = ET.SubElement(libro1,"autor")
autor1.text="Marco Aurelio"


#creación de otro subelemento
libro2 = ET.SubElement(root,"libro")
#añadir atributo
libro2.set("id","2")
titulo2 = ET.SubElement(libro2,"titulo")
titulo2.text="interpretación de los sueños"
autor2 = ET.SubElement(libro2,"autor")
autor2.text="Sigmund Freud"

#creación de otro subelemento
libro3 = ET.SubElement(root,"libro")
#añadir atributo
libro3.set("id","3")
titulo3 = ET.SubElement(libro3,"titulo")
titulo3.text="Santa Suerte"
autor3 = ET.SubElement(libro3,"autor")
autor3.text="Jorge Franco"

#creación de otro contexto
sucursal = ET.SubElement(root,"sucursal")
#añadir atributo
sucursal.set("id","1")
sucursal.set("nombre","arboleda")
direccion = ET.SubElement(sucursal,"direccion")
direccion.text="esta sucursal queda en arboleda"
encargado= ET.SubElement(sucursal,"encargado")
encargado.text="Sigmund Freud"

#creacion del arbol

tree=ET.ElementTree(root)

tree.write(r"C:\Users\pipe_\OneDrive\Desktop\inventario.xml",encoding="utf-8",xml_declaration=True)

print("Archivo creado de manera exitosa")

