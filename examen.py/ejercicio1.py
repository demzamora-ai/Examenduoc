#productos = {modelo: [marca, pantalla, RAM, disco, GB de DD, procesador, video],
productos = {'8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
'2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
'123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
'342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'],
}

#stock = {modelo: [precio, stock], ...]

stock = {'8475HD': [387990,10], '2175HD': [327990,4], 'JjfFHD': [424990,1],
'fgdxFHD': [664990,21], '123FHD': [290890,32], '342FHD': [444990,7],
'GF75HD': [749990,2], 'UWU131HD': [349990,1], 'FS1230HD': [249990,0],
}

tipo_buscado = 0 

def diccionario_productos():
       print(diccionario_productos)

def diccionario_stock():
      print(diccionario_stock)

opcion_seleccionada= 0
opcion = 0 
while (True):
                    
                    def leer_opcion():
                        print("*** MENU PRINCIPAL ***")
                        print("1. Stock marca")
                        print("2. Búsqueda por precio")
                        print("3. Actualizar precio")
                        print("4. Salir")
                       
                        try:
                            opcion = int(input("Ingrese una opcion:  "))
                            
                            if opcion <= 0 or opcion > 4:
                                print("Debe seleccionar una opcion valida")
                            else:
                                return opcion
                        except ValueError:
                          print("Debe seleccionar una opcion valida")



                        def unidades_tipo(tipo_buscado , diccionario_productos, diccionario_stock):
                           tipo_buscado = tipo_buscado.strip().lower()
                           cantidad_productos = 0:

                        for codigo_producto, productos in diccionario_productos.items():
                            if tipo_buscado  == productos[1]:
                                                                                
                                for codigo_producto_stock, stock in diccionario_stock.items():
                                 if codigo_producto == codigo_producto_stock:
                                  cantidad_productos == codigo_producto_stock
                                                                        
                                cantidad_productos == += stock [1]
                                break

                            print(f"La cantidad de productos disponibles para el {tipo_buscado} es {cantidad_productos}")
                    def busqueda_precio(p_min, p_max, diccionario_productos, diccionario_stock):
                            lista_productos_rango = []
                            for codigo_bodega, productos_stock in diccionario_stock.items():
                                if codigo_producto == codigo_bodega:
                                        lista_productos_rango.append(f"{diccionario_productos}[0]--{codigo_producto}")
                                        break
                            if len (lista_productos_rango) > 0:
                                    lista_productos_rango.sort()
                                    for diccionario_productos in lista_productos_rango:
                                            print(diccionario_productos)
                            else:
                                    print("No hay productos en ese rango de precios")
                    def buscar_codigo(codigo_buscado, diccionario_productos):
                            codigo_buscado = codigo_buscado.strip().upper()
                            for llave_producto in diccionario_productos.keys():
                                    if codigo_buscado == llave_producto:
                                            return True
                                    else:
                                            return False
                                    

                          
                              

                                                                    
                                                                
