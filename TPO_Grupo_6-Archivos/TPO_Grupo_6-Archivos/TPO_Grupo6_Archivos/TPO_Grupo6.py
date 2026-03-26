import os
import json

#----------------------------------Generales----------------------------------#

def ingresarUnNumero():
    '''
    info: valida que el dato ingresado sea un numero
    input: un input de cualquier tipo
    output: un numero entero
    '''
    valido = False
    while valido == False: 
        try: #Se pide que se ingrese el dato, si el dato es valido (un numero) se sale del cilco while
            dato = int(input(">>>>> "))
            valido = True
        except ValueError: #Si el dato no es un numero entero (int) se vuelve a pedir que ingrese el numero
            print("Error!. El dato ingresado debe ser un caracter numerico... \a")         
    return dato

def validacionDeEntradas(entradaMinima, entradaMaxima): #CAMBIADO (una pequeña correcion sobre el mensaje para casos especificos)
    '''
    info: Validacion de entradas
    input: Un numero entre x-n
    output: Continua si el valor esta entre x-n, sino queda en el bucle pidiendo dato hasta que se le proporcione
    '''
    opcionMenu = -1
    valorCorrecto = False
    while valorCorrecto == False and opcionMenu != 0:
        try: #Se utiliza la funcion ingresarUnNumero para que el usuario ingrese un numero, si este es valido se sale del ciclo while
            opcionMenu = ingresarUnNumero()
            assert ((opcionMenu >= entradaMinima and opcionMenu <= entradaMaxima) or opcionMenu == 0), f"Porfavor, ingresa una de opciones valida. (Entre [{entradaMinima}] y [{entradaMaxima}]) \a" #Valida que el numero este entre las ocpiones validas
            valorCorrecto = True
        except AssertionError as mensaje: #Si no esta entre las opciones validas le dice que eliga una de las opciones en pantalla
            print(mensaje)
    return opcionMenu

def buscarEnCSV(direccionArchivo, legajo=None):
    '''
    info: Devuelve arary de arrays. Devuelve array con numeros de legajos si legajo es None
    input: Archivo, legajo a buscar
    output: Devuelve arary de arrays. Devuelve array con numeros de legajos si legajo es None
    '''

    try:
        arch = open(direccionArchivo, "r")
        arrayInfo = []
        for linea in arch:
            linea = linea.rstrip("\n")
            linea = linea.split(",") 
            if legajo == None:
                arrayInfo.append(linea[0])
            elif legajo in linea:
                for elemento in linea:
                    subArray = []
                    elemento = elemento.split(";")
                    for subElemento in elemento:
                        if subElemento.isdigit():
                            subElemento = int(subElemento) #pasa todo a int.
                        subArray.append(subElemento)
                    arrayInfo.append(subArray)
                break
    
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            arch.close()
        except NameError:
            pass
    return arrayInfo if arrayInfo != [] else -1 

def buscarEnJSON(direccionArchivo, dato=None):
    '''
    info: devuelve un diccionario. en el caso que dato no sea indicado, devuelve un array con todas las keys
    input: Archivo, dato a buscar
    output: devuelve un diccionario. en el caso que dato no sea indicado, devuelve un array con todas las keys
    ''' 
    objetoBuscado = None   #inicializamos la variable aca para que exista en todo el codigo de la funcion 
    try:
        arch = open(str(direccionArchivo), "r")
        try:
            objetoJson = json.load(arch)
            if dato != None:
                objetoBuscado = objetoJson[f"{dato}"]
            else:
                objetoBuscado = list(objetoJson.keys())
        except json.decoder.JSONDecodeError:
            print("Error de decodificacion JSON.")
        except KeyError:
            objetoBuscado = None
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            arch.close()
        except NameError:
            pass
    return objetoBuscado if objetoBuscado != None else -1 

def reescribirEnJSON(direccionArchivo, key1,key2, valorAreescribir):
    '''
    info: Escribe en un archivo JSON
    input: Direccion del arvhico, claves (keys), datos a escirbir
    output: JSON formateado en el archivo
    '''
    try:
        key1 = str(key1)
        arch = open(str(direccionArchivo), "r")
        try:
            archLegible = json.load(arch)
            if key1 in archLegible:
                if key2 in archLegible[key1]:
                    archLegible[key1][key2] = valorAreescribir
                    print("Valor reescrito correctamente.")
            else:
                print("La clave no existe en el archivo JSON.")
        except json.decoder.JSONDecodeError:
            print("Error de decodificacion JSON.")
        except KeyError:
            print('La clave no existe en el archivo JSON.')
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            arch.close()
        except NameError:
            pass
    try:
        arch = open(str(direccionArchivo), "w")
        json.dump(archLegible, arch, indent=1)
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo escribir en el archivo")

def agregarAlumnoAMateriaEnCSV(direccionArchivo, legajo, idMateria): #NUEVO

    if legajo == -1:
        return "Legajo inextistente"

    try:
        archivoOriginal = open(str(direccionArchivo), "r")
        archivoAuxiuliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "w")
        legajoEncontrado = False
        for linea in archivoOriginal:
            linea = linea.rstrip("\n")
            print(linea)
            if legajo in linea:
                legajoEncontrado = True
                if idMateria in linea:
                    print("El alumno ya esta inscripto en la materia.")
                else:
                    linea = linea + f",{idMateria}"
                    print("Alumno agregado a la materia correctamente.")
                    print(linea)
            
            archivoAuxiuliar.write(linea + "\n")

        if legajoEncontrado == False:
            archivoAuxiuliar.write(f"{legajo},{idMateria}" + "\n")

    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            archivoOriginal.close()
            archivoAuxiuliar.close()
        except NameError:
            pass

    try:
        archivoOriginal = open(str(direccionArchivo), "w")
        archivoAuxiliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "r")
        for linea in archivoAuxiliar:
            archivoOriginal.write(linea)

    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            archivoOriginal.close()
            archivoAuxiuliar.close()
        except NameError:
            pass

def separadorAnchoPantalla(sign="-"): 
    '''
    info: Genera un separador de pantalla utilizando el modulo os
    input: El modulo os extrae el ancho de la terminal, devuelve una tupla (columnas, filas)
    output: Imprime el caracter "-"*[cantidad de columnas de la terminal]
    '''
    #excepcion agregada por temas esteticos y prolijidad.
    print(str(sign)*os.get_terminal_size()[0]) #conversado con el profe, permitido el [11/9/25]
    
#---------------------------------Alumnos----------------------------------#

# 0 - Volver 
# 1 - Ver listado de alumnos
# 2 - Ver reporte de alumno 
# 3 - Dar de alta
# 4 - Dar de baja
# 5 - Reactivar alumno
# 6 - Modificar un dato de un alumno

def mostrarEstado(estado):
    '''
    info: Muestra el estado como texto para el usuario
    input: estado (True o False)
    output: "Activo" si es True, "Inactivo" si es False
    '''
    if estado == True:
        return "Activo"
    else:
        return "Inactivo"

def mostrarAlumnos():
    '''
    info: muestra la lista de todos los alumnos en modo tabla
    input: lee desde JSON
    output: imprime todos los alumnos en formato tabla
    '''
    arrayAlumnosExistentes = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON")
    if arrayAlumnosExistentes == -1:
        print("No hay alumnos registrados...")
        return
    print("Legajo    | Alumnos              | Estado")
    separadorAnchoPantalla()
    for key in arrayAlumnosExistentes:
            alumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", key)
            estado = alumno["estado"]
            estadoTexto = mostrarEstado(estado)
            print(f"{key:<10}| {alumno["nombre"]:<20} | {estadoTexto:<10}", end=" ")
            print()

def mostrarAlumnosPorEstado(filtro): 
    '''
    info: muestra la lista de alumnos con el estado determinado en el filtro, en modo tabla
    input: lee desde JSON
    output: imprime los alumnos con el estado determinado en el filtro, en formato tabla
    '''
    arrayAlumnosExistentes = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON")
    if arrayAlumnosExistentes == -1:
        print("No hay alumnos registrados...")
        return
    print("Legajo    | Alumnos              | Estado")
    separadorAnchoPantalla()
    for key in arrayAlumnosExistentes:
            alumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", key)
            estado = alumno["estado"]
            if estado == filtro:
                estadoTexto = mostrarEstado(estado)
                print(f"{key:<10}| {alumno["nombre"]:<20} | {estadoTexto:<10}", end=" ")
                print()
                
def mostrarAlumnosPorCursada(filtro=0): 
    '''
    info: muestra la lista de alumnos que cursan materias o que no lo hacen, dependiendo del filtro, en modo tabla
    input: lee desde JSON
    output: imprime todos los alumnos que cursan materias o que no lo hacen, dependiendo del filtro, en formato tabla
    '''
    arrayAlumnosExistentes = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON")
    if arrayAlumnosExistentes == -1:
        print("No hay alumnos registrados...")
        return
    print("Legajo    | Alumnos              | Estado")
    separadorAnchoPantalla()
    if filtro == -1: 
        for key in arrayAlumnosExistentes:
                alumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", key)
                if buscarEnCSV("TPO_Grupo6_Archivos\BDNotas.CSV", key) == -1:
                    estado = alumno["estado"]
                    estadoTexto = mostrarEstado(estado)
                    print(f"{key:<10}| {alumno["nombre"]:<20} | {estadoTexto:<10}", end=" ")
                    print()
    else:
        for key in arrayAlumnosExistentes:
                alumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", key)
                if buscarEnCSV("TPO_Grupo6_Archivos\BDNotas.CSV", key) != -1:
                    estado = alumno["estado"]
                    estadoTexto = mostrarEstado(estado)
                    print(f"{key:<10}| {alumno["nombre"]:<20} | {estadoTexto:<10}", end=" ")
                    print()


def buscarAlumnoPorLegajo():
    '''
    info: pide el num de legajo o nombre para buscarlo
    input: permite buscar por legajo o nombre. Si hay multiples coincidencias por nombre, muestra lista y pide elegir por legajo
    output: pide datos hasta que el usuario ingrese 0 o encuentre el alumno; muestra datos si existe o error si no.
    '''
    # Inicializar variables
    legajo = -1
    informacionAlumno = None
    encontrado = False
    
    # Bucle principal: se repite hasta que se encuentre un alumno o el usuario decida volver
    while encontrado == False:
        # PASO 1: Mostrar menu de opciones de busqueda
        print("Seleccione una opcion de busqueda:")
        print("0 - Volver")
        print("1 - Buscar por legajo")
        print("2 - Buscar por nombre")
        separadorAnchoPantalla()
        opcionBusqueda = validacionDeEntradas(0, 2)
        
        # PASO 2: Procesar la opcion elegida por el usuario
        if opcionBusqueda == 0:
            # Opcion 0: El usuario quiere volver, salir del bucle
            informacionAlumno = None
            legajo = 0
            encontrado = True
            
        elif opcionBusqueda == 1:
            # Opcion 1: Busqueda por legajo (metodo tradicional)
            print("Ingrese el número de legajo del alumno (0 para volver): ")
            legajo = ingresarUnNumero()
            
            if legajo == 0:
                # El usuario ingreso 0, volver al menu de busqueda
                informacionAlumno = None
            else:
                # Buscar el alumno en el JSON por legajo
                informacionAlumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", str(legajo))
                if informacionAlumno == -1:
                    # No se encontro el legajo, mostrar error y volver a pedir
                    print("Error! No hay nigun alumno registrado con ese legajo...")
                else:
                    # Se encontro el alumno, salir del bucle
                    encontrado = True
                    
        elif opcionBusqueda == 2:
            # Opcion 2: Busqueda por nombre (metodo nuevo)
            nombreBuscado = input("Ingrese el nombre del alumno a buscar: ")
            
            if nombreBuscado.strip() == "":
                # El usuario no ingreso nada, mostrar error y volver a pedir
                print("Error! Debe ingresar un nombre...")
            else:
                # PASO 2.1: Obtener todos los legajos del JSON
                arrayAlumnosExistentes = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON")
                alumnosCoincidentes = []
                
                # PASO 2.2: Recorrer todos los alumnos y buscar coincidencias con el nombre
                for key in arrayAlumnosExistentes:
                    alumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", key)
                    # Busqueda case-insensitive (no importan mayusculas/minusculas) y por coincidencia parcial
                    if nombreBuscado.lower() in alumno["nombre"].lower():
                        alumnosCoincidentes.append([key, alumno["nombre"]])
                
                # PASO 2.3: Analizar cuantas coincidencias se encontraron
                if len(alumnosCoincidentes) == 0:
                    # No se encontraron coincidencias, mostrar error y volver a pedir
                    print("Error! No se encontraron alumnos con ese nombre...")
                    
                elif len(alumnosCoincidentes) == 1:
                    # Se encontro solo una coincidencia, seleccionarla automaticamente
                    legajo = int(alumnosCoincidentes[0][0])
                    informacionAlumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", str(legajo))
                    print(f"Alumno encontrado: {informacionAlumno['nombre']} - Legajo: {legajo}")
                    encontrado = True
                    
                else:
                    # Se encontraron multiples coincidencias, mostrar lista y pedir que elija
                    print(f"Se encontraron {len(alumnosCoincidentes)} alumnos con ese nombre:")
                    separadorAnchoPantalla()
                    print("Legajo    | Nombre")
                    separadorAnchoPantalla()
                    # Mostrar todos los alumnos que coinciden
                    for alumno in alumnosCoincidentes:
                        print(f"{alumno[0]:<10}| {alumno[1]:<20}")
                    separadorAnchoPantalla()
                    
                    # PASO 2.4: Pedir al usuario que seleccione uno por legajo
                    print("Ingrese el legajo del alumno que desea seleccionar (0 para volver): ")
                    legajo = ingresarUnNumero()
                    
                    if legajo == 0:
                        # El usuario ingreso 0, volver al menu de busqueda
                        informacionAlumno = None
                    else:
                        # PASO 2.5: Verificar que el legajo ingresado este en la lista de coincidencias
                        legajoEncontrado = False
                        for alumno in alumnosCoincidentes:
                            if str(legajo) == alumno[0]:
                                legajoEncontrado = True
                                break
                        
                        if legajoEncontrado:
                            # El legajo esta en la lista, buscar la informacion y salir del bucle
                            informacionAlumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", str(legajo))
                            encontrado = True
                        else:
                            # El legajo no esta en la lista, mostrar error y volver a pedir
                            print("Error! El legajo ingresado no esta en la lista de coincidencias...")
    
    # PASO 3: Retornar la informacion del alumno encontrado (o None si no se encontro) y el legajo
    return informacionAlumno,legajo

def reporteAlumno():
    '''
    info: Genera un reporte de un alumno con su promedio por materia y su promedio general
    input: Bases de datos de materias, notas y alumnos
    output: Reporte en pantalla
    '''
    calcularPromedio = lambda inicial,notas: sum(notas[int(inicial):]) / (len(notas) - int(inicial)) if len(notas) > 1 else 0 

    informacionAlumno,legajo = buscarAlumnoPorLegajo()
    if informacionAlumno == None:
        return print("Volviendo al menu principal...")
    
    separadorAnchoPantalla()
    estado = informacionAlumno["estado"]
    estadoTexto = mostrarEstado(estado)
    print(f"Mostrando reporte de el alumno {informacionAlumno["nombre"]} - Legajo: {legajo} - Estado: {estadoTexto}")
    separadorAnchoPantalla()

    notasDelAlumno = buscarEnCSV("TPO_Grupo6_Archivos\BDNotas.CSV", str(legajo))
    if notasDelAlumno == -1 or len(notasDelAlumno) == 1:
        return print("El alumno no esta inscripto a nignuna materia")

    promedioTotal = []
    for i in notasDelAlumno:
        if i != notasDelAlumno[0]:
            promedio = calcularPromedio(1,i)
            promedioTotal.append(promedio)
            materia = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(i[0]))
            print(f"{materia["nombre"]:<14} | {promedio:.2F}")

    separadorAnchoPantalla()
    print(f"Promedio de el alumno: {calcularPromedio(0,promedioTotal):.2F}")


def altaAlumno():
    '''
    info: dar de alta un nuevo alumno
    input: lee desde JSON
    output: agrega el alumno al JSON con estado True (activo)
    '''
    legajoUnico = False
    alumnoExistentes = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON")
    while legajoUnico == False:
        print("Ingrese el nuevo legajo, debe ser un numero de 4 digitos: ")
        legajoNuevo = str(validacionDeEntradas(1000, 9999))

        if legajoNuevo in alumnoExistentes:
            print("Error! Ese legajo ya existe, ingrese otro...")
        elif legajoNuevo == "0":
            break
        else:
            legajoUnico = True

    if legajoUnico == False:
        print("Volviendo al menu principal....")
        return 

    nombreNuevo = input("Ingrese el nombre del nuevo alumno: ")
    
    # Leer el JSON actual
    try:
        arch = open("TPO_Grupo6_Archivos/BDAlumnos.JSON", "r")
        alumnosDict = json.load(arch)
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
        return
    finally:
        try:
            arch.close()
        except NameError:
            pass
    
    # Agregar nuevo alumno con estado True (activo)
    alumnosDict[legajoNuevo] = {
        "nombre": nombreNuevo,
        "estado": True
    }
    
    # Escribir de vuelta al JSON
    try:
        arch = open("TPO_Grupo6_Archivos/BDAlumnos.JSON", "w")
        json.dump(alumnosDict, arch, indent=1)
        print(f"Alumno dado de alta correctamente con legajo: {legajoNuevo}")
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo escribir en el archivo")
    finally:
        try:
            arch.close()
        except NameError:
            pass


def bajaAlumno():
    '''
    info: Dar de baja (logica) a un alumno
    input: lee desde JSON
    output: el alumno tendra estado False (inactivo)
    '''
    informacionAlumno, legajo = buscarAlumnoPorLegajo()
    if informacionAlumno == None:
        return print("Volviendo al menu principal...")
    
    estadoActual = informacionAlumno["estado"]
    
    if estadoActual == False:
        return print("El alumno ya está dado de baja...")
    
    estadoTexto = mostrarEstado(estadoActual)
    print(f"Alumno encontrado: {informacionAlumno['nombre']} - Estado actual: {estadoTexto}")
    print("¿Está seguro de dar de baja a este alumno?")
    print("1 - Sí")
    print("2 - No")
    confirmacion = validacionDeEntradas(1, 2)
    
    if confirmacion == 1:
        reescribirEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", str(legajo), "estado", False)
        print(f"Alumno {informacionAlumno['nombre']} dado de baja correctamente.")
    else:
        print("Operación cancelada.")
            
def reactivarAlumno(): 
    '''
    info: Reactivar (cambiar estado a True) solo si el alumno está False (inactivo)
    input: lee desde JSON
    output: actualiza el estado a True (activo) si corresponde
    '''
    informacionAlumno, legajo = buscarAlumnoPorLegajo()
    if informacionAlumno == None:
        return print("Volviendo al menu principal...")
    
    estadoActual = informacionAlumno["estado"]
    
    if estadoActual == True:
        return print("El alumno ya está Activo. No se realizaron cambios.")
    
    reescribirEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", str(legajo), "estado", True)
    print(f"Alumno {informacionAlumno['nombre']} reactivado correctamente.")

def modificarNombreAlumno():
    '''
    info: Modificar el nombre de un alumno existente
    input: lee desde JSON
    output: actualiza el nombre en el JSON
    '''
    informacionAlumno, legajo = buscarAlumnoPorLegajo()
    if informacionAlumno == None:
        return print("Volviendo al menu principal...")
    
    nuevoNombre = input("Ingrese el nuevo nombre: ")
    reescribirEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", str(legajo), "nombre", nuevoNombre)
    print("Nombre modificado correctamente.")

def modificarLegajoAlumno():
    '''
    info: Modificar el legajo de un alumno existente
    input: lee desde JSON y CSV
    output: actualiza el legajo en JSON y CSV de notas
    '''
    # PASO 1: Buscar el alumno que se quiere modificar
    informacionAlumno, legajoViejo = buscarAlumnoPorLegajo()
    legajoViejo = str(legajoViejo)
    if informacionAlumno == None:
        return print("Volviendo al menu principal...")
    
    # PASO 2: Mostrar informacion del alumno seleccionado
    print(f"Alumno seleccionado: {informacionAlumno['nombre']} - Legajo actual: {legajoViejo}")
    
    # PASO 3: Pedir el nuevo legajo y validar que no exista
    legajoUnico = False
    alumnoExistentes = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON")
    while legajoUnico == False:
        print("Ingrese el nuevo legajo, debe ser un numero de 4 digitos: ")
        legajoNuevo = str(validacionDeEntradas(1000, 9999))

        if legajoNuevo in alumnoExistentes:
            print("Error! Ese legajo ya existe, ingrese otro...")
        elif legajoNuevo == "0":
            break
        else:
            legajoUnico = True

    if legajoUnico == False:
        print("Volviendo al menu principal....")
        return 
    
    # PASO 4: Leer todo el JSON de alumnos
    try:
        arch = open("TPO_Grupo6_Archivos/BDAlumnos.JSON", "r")
        alumnosDict = json.load(arch)
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
        return
    finally:
        try:
            arch.close()
        except NameError:
            pass
    
    # PASO 5: Guardar los datos del alumno y eliminar la entrada vieja
    alumnosDict[legajoNuevo] = alumnosDict[legajoViejo]
    alumnosDict[legajoNuevo] = alumnosDict.pop(legajoViejo)
    
    # PASO 7: Escribir los cambios en el JSON
    try:
        arch = open("TPO_Grupo6_Archivos/BDAlumnos.JSON", "w")
        json.dump(alumnosDict, arch, indent=1)
        print(f"Legajo modificado correctamente de {legajoViejo} a {legajoNuevo}")
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo escribir en el archivo")
        return
    finally:
        try:
            arch.close()
        except NameError:
            pass
    
    # PASO 8: Actualizar el legajo en el CSV de notas si el alumno tiene notas
    try:
        archivoOriginal = open("TPO_Grupo6_Archivos/BDNotas.CSV", "r")
        archivoAuxiuliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "w")
        for linea in archivoOriginal:
            if legajoViejo in linea[:4]:
            #--Convierte la linea a un array si el legajo coincide--#
                linea = linea.rstrip("\n")
                linea = linea.split(",") 
                linea[0] = legajoNuevo
            
            #--De aca en adelante va la reescritura, de array a linea--#
                linea = ",".join(linea)
                linea = linea + "\n"
                print(linea, "esto se escribe")
            archivoAuxiuliar.write(linea)
            
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            archivoOriginal.close()
            archivoAuxiuliar.close()
        except NameError:
            pass

            #--Reescritura en el archivo original--#

    try:
        archivoOriginal = open("TPO_Grupo6_Archivos/BDNotas.CSV", "w")
        archivoAuxiliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "r")
        for linea in archivoAuxiliar:
            archivoOriginal.write(linea)

    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            archivoOriginal.close()
            archivoAuxiuliar.close()
        except NameError:
            pass

#----------------------------------Materias----------------------------------#

def seleccionarBusquedaMateria():
    '''
    info: Busqueda de una materia por su ID
    input: Lee desde JSON de materias
    output: El ID de la materia seleccionada o -1 si no se encuentra
    '''
    # PASO 1: Mostrar todas las materias con sus IDs
    listaDeMaterias = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON")
    print("Materias disponibles:")
    separadorAnchoPantalla()
    for key in listaDeMaterias:
        materia = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", key)
        print(f"[{key}] - {materia['nombre']}")
    separadorAnchoPantalla()
    
    # PASO 2: Pedir que ingrese el ID de la materia
    print("Ingrese el ID de la materia: ")
    idMateria = ingresarUnNumero()
    
    # PASO 3: Verificar que el ID exista
    chequeoID = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria))
    if chequeoID != -1:
        return str(idMateria)
    else:
        return -1

def reporteMateria():
    '''
    info: Genera un reporte de una materia con el promedio de cada alumno y sus notas
    input: Bases de datos de materias, notas y alumnos y la materia a buscar
    output: Reporte en pantalla
    '''
    calcularPromedio = lambda inicial,notas: sum(notas[int(inicial):]) / (len(notas) - int(inicial)) if len(notas) > 1 else 0 
    
    materiaSeleccionada = int(seleccionarBusquedaMateria())

    if materiaSeleccionada == -1:
        return print("No se encuentra la materia buscada, volviendo al menu de materias...") 
    
    infoMateria = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(materiaSeleccionada))

    separadorAnchoPantalla()
    print(f"Mostrando reporte de materia: {infoMateria['nombre']} [{materiaSeleccionada}]")
    print(f'Legajo | {"Nombre y apellido":<19} | Promedio | Notas')
    separadorAnchoPantalla()

    hayInfoMateria = False

    alumnos = buscarEnCSV("TPO_Grupo6_Archivos/BDNotas.CSV")

    for i in alumnos:
        notasDelAlumno = buscarEnCSV("TPO_Grupo6_Archivos/BDNotas.CSV", i)
        for j in notasDelAlumno:
            infoAlumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", i)
            if j[0] == materiaSeleccionada:
                promedio = calcularPromedio(1,j)
                print(f'{i:<6} | {infoAlumno["nombre"]:<19} ', end="")
                for notas in j:
                    print(f'| {notas if notas != materiaSeleccionada else f"{promedio:.2f}":^9}', end="")
                print("|",end="")
                hayInfoMateria = True
                print()

    if hayInfoMateria == False:
        return print("No hay informacion sobre esta materia")


def agregarNota(): #NUEVO
    materiaSeleccionada = seleccionarBusquedaMateria()
    
    if materiaSeleccionada == -1:
        return print("No se encuentra la materia buscada, volviendo al menu de materias...")
    idMateria = int(materiaSeleccionada)
    print("Ingrese el/los legajo/s de los alumnos a agregar nota (deben estar separados por espacio): ")
    legajosDeAlumnosAAgregar = input(">>>>> ").split()
    
    for legajo in legajosDeAlumnosAAgregar:
        infoAlumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", legajo)
        if infoAlumno != -1: 
            print(f"Ingrese la nueva nota para el alumno de legajo {legajo}, debe ser un valor entre 0 y 10")
            nuevaNota = validacionDeEntradas(0, 10)
            agregarNotaEnCSV("TPO_Grupo6_Archivos/BDNotas.CSV", legajo, str(idMateria), str(nuevaNota))  
        else: 
            print(f"El alumno con legajo {legajo} no existe, sera omitido.")

def agregarNotaEnCSV(direccionArchivo, legajo, idMateria, nota): #NUEVO
    
    try:
        archivoOriginal = open(str(direccionArchivo), "r")
        archivoAuxiuliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "w")
        notaAgregada = False
        materiaEncontrada = False
        for linea in archivoOriginal:
            if legajo in linea[:4]:
            #--Convierte la linea a un array si el legajo coincide--#
                arrayLinea = []
                linea = linea.rstrip("\n")
                linea = linea.split(",") 
                for elemento in linea:
                    elemento = elemento.split(";")
                    if elemento[0] == idMateria:
                        materiaEncontrada = True
                        if len(elemento) < 6:
                            elemento.append(nota)
                            notaAgregada = True
                    arrayLinea.append(elemento)
            
            #--De aca en adelante va la reescritura, de array a linea--#

                arrayAEscribir = []
                for i in range(0,len(arrayLinea)):
                    elementoString = ";".join(arrayLinea[i])
                    arrayAEscribir.append(elementoString)
            
                linea = ",".join(arrayAEscribir)
                linea = linea + "\n"
            archivoAuxiuliar.write(linea)
            
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            archivoOriginal.close()
            archivoAuxiuliar.close()
        except NameError:
            pass

            #--Reescritura en el archivo original--#

    if materiaEncontrada == False:
        print(f"El alumno con legajo {legajo}, no esta ingresado en la materia")
    elif notaAgregada == False:
        print(f"El alumno con legajo {legajo}, tiene el numero maximo de notas")
    else:
        print("Nota agregada correctamente")


    try:
        archivoOriginal = open(str(direccionArchivo), "w")
        archivoAuxiliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "r")
        for linea in archivoAuxiliar:
            archivoOriginal.write(linea)

    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            archivoOriginal.close()
            archivoAuxiuliar.close()
        except NameError:
            pass
        
def agregarAlumnoAMateria(): #NUEVO
    '''
    info: Agrega uno o varios alumnos a una materia
    input: lee desde JSON y CSV
    output: Agrega los alumnos a la materia en el CSV de notas
    '''
    materiaSeleccionada = seleccionarBusquedaMateria()
    
    if materiaSeleccionada == -1:
        return print("No se encuentra la materia buscada, volviendo al menu de materias...")
    idMateria = int(materiaSeleccionada)
    infoMateria = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria))
    if infoMateria == -1:
        return print("No se encontró la materia buscada...")
    estadoMateria = infoMateria["estado"]
    if estadoMateria == False:
        return print("La materia seleccionada esta inactiva por lo que no puedes agregar alumnos.")
    print("Ingrese el/los legajo/s de los alumnos a agregar a la materia (deben estar separados por espacio): ")
    legajosDeAlumnosAAgregar = input(">>>>> ").split()
    
    for legajo in legajosDeAlumnosAAgregar:
        infoAlumno = buscarEnJSON("TPO_Grupo6_Archivos/BDAlumnos.JSON", legajo)
        if infoAlumno != -1: 
            if infoAlumno["estado"] == True: 
                agregarAlumnoAMateriaEnCSV("TPO_Grupo6_Archivos/BDNotas.CSV", legajo, str(idMateria)) # Agregar el alumno a la materia en el CSV                
            else:
                print(f"El alumno {infoAlumno[legajo]['nombre']} está inactivo, sera omitido.")
        else: 
            print(f"El alumno con legajo {legajo} no existe, sera omitido.")
            
    print("Volviendo al menu principal...")
        
def altaMateria():
    '''
    info: Agrega una nueva materia y si ya se encuentra pide el id nuevamente
    inputs: lee desde JSON
    output: agrega la materia nueva al JSON con estado True (activo) por defecto
    '''
    print("Ingrese el ID de la materia, debe ser un numero de 3 digitos: ")
    nuevoId = validacionDeEntradas(100, 999)
    materiaExistente = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(nuevoId))
    
    while materiaExistente != -1:   # mientras lo encuentre
        print("La materia ya existe, intente nuevamente.")
        print("Ingrese el ID de la materia, debe ser un numero de 3 digitos: ")
        nuevoId = validacionDeEntradas(100, 999)
        materiaExistente = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(nuevoId))
    
    nombre = input("Ingrese el nombre de la materia: ")
    
    # Leer el JSON actual
    try:
        arch = open("TPO_Grupo6_Archivos/BDMaterias.JSON", "r")
        materiasDict = json.load(arch)
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
        return
    finally:
        try:
            arch.close()
        except NameError:
            pass
    
    # Agregar nueva materia con estado True (activo) por defecto
    materiasDict[str(nuevoId)] = {
        "nombre": nombre,
        "estado": True
    }
    
    # Escribir de vuelta al JSON
    try:
        arch = open("TPO_Grupo6_Archivos/BDMaterias.JSON", "w")
        json.dump(materiasDict, arch, indent=1)
        print("Materia dada de alta con éxito.")
    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo escribir en el archivo") 
    finally:
        try:
            arch.close()
        except NameError:
            pass
    
def bajaMateria():
    """
    info: Dar de baja (logica) una materia del JSON
    input: lee desde JSON
    output: cambia el estado True a False (inactivo)
    """
    materiaSeleccionada = seleccionarBusquedaMateria()
    if materiaSeleccionada == -1:
        return print("No se encuentra la materia buscada, volviendo al menu de materias...")
    
    idMateria = int(materiaSeleccionada)
    infoMateria = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria))
    
    if infoMateria == -1:
        return print("No se encontró una materia con ese ID, intente de nuevo.")
    
    estadoActual = infoMateria["estado"]
    
    if estadoActual == False:
        return print("La materia ya está dada de baja.")
    
    print(f"Materia encontrada: {infoMateria['nombre']}")
    print("¿Está seguro de darla de baja?")
    print("1 - Si")
    print("2 - No")
    confirmacion = validacionDeEntradas(1, 2)
    
    if confirmacion == 1:
        reescribirEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria), "estado", False)
        print("Materia dada de baja correctamente.")
    else:
        print("Operación cancelada.")

def reactivarMateria():
    """
    Info: Reactivar materia 
    input: lee desde JSON
    output: Cambia el estado False a True (activo) 
    """
    materiaSeleccionada = seleccionarBusquedaMateria()
    if materiaSeleccionada == -1:
        return print("No se encuentra la materia buscada, volviendo al menu de materias...")
    
    idMateria = int(materiaSeleccionada)
    infoMateria = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria))
    
    if infoMateria == -1:
        return print("No se encontró una materia con ese ID, intente de nuevo.")
    
    estadoActual = infoMateria["estado"]
    
    if estadoActual == True:
        return print("La materia ya se encuentra activa.")
    
    reescribirEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria), "estado", True)
    print(f"{infoMateria['nombre']} reactivada correctamente.")

def modificarNombreMateria(): 
    '''
    info: Modifica el nombre de la materia guardada 
    inputs: lee desde JSON
    output: El nombre de la materia se modifico por el nuevo nombre solicitado
    '''
    materiaSeleccionada = seleccionarBusquedaMateria()
    if materiaSeleccionada == -1:
        return print("No se encuentra la materia buscada, volviendo al menu de materias...")
    
    idMateria = int(materiaSeleccionada)
    infoMateria = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria))
    
    if infoMateria == -1:
        return print("No existe ninguna materia con ese ID.")
    
    print(f"Materia actual: {infoMateria['nombre']}")
    nuevoNombre = input("Ingrese el nuevo nombre: ")
    reescribirEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", str(idMateria), "nombre", nuevoNombre)
    print("Nombre actualizado con éxito.") 

def modificarNota(): #NUEVO
    '''
    info: Modifica una nota existente de un alumno en una materia
    input: lee desde JSON y CSV
    output: Modifica una nota en el CSV de notas
    '''
    informacionAlumno, legajo = buscarAlumnoPorLegajo()
    if informacionAlumno == None:
        print("Volviendo al menu principal...")
    if informacionAlumno["estado"] == False:
        print("El alumno seleccionado esta inactivo, volviendo al menu principal...")
    materiaSeleccionada = seleccionarBusquedaMateria()
    if materiaSeleccionada == -1:
        print("No se encuentra la materia buscada, volviendo al menu de materias...")
    idMateria = materiaSeleccionada
    infoMateria = buscarEnJSON("TPO_Grupo6_Archivos/BDMaterias.JSON", idMateria)
    if infoMateria == -1:
        return print("No se encontró la materia buscada...")
    try:
        archivoOriginal = open("TPO_Grupo6_Archivos/BDNotas.CSV", "r")
        archivoAuxiuliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "w")
        notaModificada = False
        materiaEncontrada = False
        for linea in archivoOriginal:
            linea = linea.rstrip("\n")
            if str(legajo) in linea:
                if idMateria in linea:
                    materiaEncontrada = True
                    partes = linea.split(",") 
                    registro = []
                    for i in range(len(partes)):
                        elementos = partes[i].split(";")
                        registro.append(elementos)
                    cantidadNotas, indice = recorrerRegistro(registro, idMateria)
                    if cantidadNotas != -1:
                        if cantidadNotas > 0:
                            notaModificada = True
                            print("Notas del alumno en la materia:")
                            for j in range(1, len(registro[indice])):
                                print(f"Nota {j} || {registro[indice][j]}")
                            print("Ingrese el numero de nota a modificar:")
                            notaAModificar = validacionDeEntradas(1, cantidadNotas)
                            print("Ingrese la nueva nota, debe ser un valor entre 0 y 10")
                            nuevaNota = validacionDeEntradas(0, 10)
                            registro[indice][notaAModificar] = str(nuevaNota)
                            lineaModificada = []
                            for i in range(0,len(registro)):
                                elementoString = ";".join(registro[i])
                                lineaModificada.append(elementoString)
                            lineaModificada = ",".join(lineaModificada)
                        else:
                            print("El alumno no tiene ninguna nota en esta materia")
                        linea = lineaModificada
            archivoAuxiuliar.write(linea + "\n")

    except (FileNotFoundError, OSError) as mensaje:
        print(f"Error: {mensaje}. No se pudo leer el archivo")
    finally:
        try:
            archivoOriginal.close()
            archivoAuxiuliar.close()
        except NameError:
            pass
        
    if materiaEncontrada == True:
        if notaModificada == True:
            try:
                archivoOriginal = open("TPO_Grupo6_Archivos/BDNotas.CSV", "w")
                archivoAuxiliar = open("TPO_Grupo6_Archivos/BDNotas_Temporal.CSV", "r")
                for linea in archivoAuxiliar:
                    archivoOriginal.write(linea)
            except (FileNotFoundError, OSError) as mensaje:
                print(f"Error: {mensaje}. No se pudo leer el archivo")
            finally:
                try:
                    archivoOriginal.close()
                    archivoAuxiuliar.close()
                except NameError:
                    pass
    else:
        print("El alumno no esta inscripto en la materia")

def recorrerRegistro(registro, dato, indice = 0, cantidadNotas = -1): #NUEVO
    for i in registro:
        if type(i) == list:
            cantidadNotas, indice = recorrerRegistro(i, dato, indice+1)
            if cantidadNotas != -1:
                break
        else:
            if i == dato:
                cantidadNotas = len(registro) - 1
                indice = indice - 1
                break
    return cantidadNotas, indice

#----------------------------------Programa principal----------------------------------#
cerrarPrograma = False
retroceder = False
opcionMenu = -1
separadorAnchoPantalla()
print("Bienvenido/a al sistema de gestion de alumnos y materias")
    
while cerrarPrograma == False:
    retroceder = False
    print("Seleccione un menu: \n 0 - Finalizar programa \n 1 - Menu alumnos \n 2 - Menu materias")
    separadorAnchoPantalla()
    opcionMenu = validacionDeEntradas(0,2)
    if opcionMenu == 1:
        while retroceder == False:
            separadorAnchoPantalla()
            print(
"""
Menu de alumnos - porfavor, seleccione una opcion:
0 - Volver 
1 - Ver listado de alumnos
2 - Ver reporte de alumno 
3 - Dar de alta un alumno
4 - Dar de baja un alumno
5 - Reactivar alumno
6 - Modificar un dato de un alumno
            """)
            opcionMenu = validacionDeEntradas(0,6)
            if opcionMenu == 1:
                separadorAnchoPantalla()
                print( 
"""
Seleccione una opcion para ver el listado:
0 - Volver
1 - Listado completo
2 - Activos
3 - Inactivos
4 - Cursando materias
5 - No cursan materias
            """)
                opcionMenu = validacionDeEntradas(0,5)
                if opcionMenu == 1:
                    separadorAnchoPantalla()
                    mostrarAlumnos()
                elif opcionMenu == 2:
                    separadorAnchoPantalla()
                    mostrarAlumnosPorEstado(True)
                elif opcionMenu == 3:
                    separadorAnchoPantalla()
                    mostrarAlumnosPorEstado(False)
                elif opcionMenu == 4:
                    separadorAnchoPantalla()
                    mostrarAlumnosPorCursada()
                elif opcionMenu == 5:
                    separadorAnchoPantalla()
                    mostrarAlumnosPorCursada(-1)
                else:
                    retroceder = True
            elif opcionMenu == 2:
                separadorAnchoPantalla()
                reporteAlumno() 
            elif opcionMenu == 3:
                separadorAnchoPantalla()
                altaAlumno()
            elif opcionMenu == 4:
                separadorAnchoPantalla()
                bajaAlumno()
            elif opcionMenu == 5:
                separadorAnchoPantalla()
                reactivarAlumno()
            elif opcionMenu == 6:
                separadorAnchoPantalla()
                print( 
"""
Seleccione una opcion para modificacion de un alumno:
0 - Volver
1 - Nota
2 - Nombre
3 - Legajo
            """)
                opcionMenu = validacionDeEntradas(0,3)
                if opcionMenu == 1:
                    separadorAnchoPantalla()
                    modificarNota()
                elif opcionMenu == 2:
                    separadorAnchoPantalla()
                    modificarNombreAlumno()
                elif opcionMenu == 3:
                    separadorAnchoPantalla()
                    modificarLegajoAlumno()
                else:
                    retroceder = True
            else:
                retroceder = True
                print("Retrocediendo...")
                separadorAnchoPantalla()
    elif opcionMenu == 2:
        while retroceder == False:
            separadorAnchoPantalla()
            print("""
Menu de materias - porfavor, seleccione una opcion:
0 - Volver 
1 - Ver reporte de una materia
2 - Agregar nota
3 - Agregar alumno a materia
4 - Dar de alta una materia
5 - Dar de baja una materia
6 - Reactivar materia
7 - Modificar nombre
            """)
            opcionMenu = validacionDeEntradas(0,7)
            if opcionMenu == 1:
                separadorAnchoPantalla()
                reporteMateria() 
            elif opcionMenu == 2:
                separadorAnchoPantalla()
                agregarNota()
            elif opcionMenu == 3:
                separadorAnchoPantalla()
                agregarAlumnoAMateria()
            elif opcionMenu == 4:
                separadorAnchoPantalla()
                altaMateria()
            elif opcionMenu == 5:
                separadorAnchoPantalla()
                bajaMateria()
            elif opcionMenu == 6:
                separadorAnchoPantalla()
                reactivarMateria()
            elif opcionMenu == 7:
                separadorAnchoPantalla()
                modificarNombreMateria()
            else:
                retroceder = True
                print("Retrocediendo...")
                separadorAnchoPantalla()
    else:
        cerrarPrograma = True
        
separadorAnchoPantalla()        
print("Finalizando programa... Gracias por usar el sistema de gestion de alumnos y materias!")