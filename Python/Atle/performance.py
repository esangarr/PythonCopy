import json
import datetime
import matplotlib.pyplot as plt


sleepInter = {1: "Noche en vela", 
              2: "Apenas dormí", 
              3: "Muy inquieto", 
              4: "Inquieto", 
              5: "Desperte a veces", 
              6: "Superficial", 
              7: "Regular", 
              8: "Bueno", 
              9: "Profundo", 
              10: "Muy profundo"}

hungerInter = {1: "Totalmente inapetente", 
               2: "Bastante inapetente", 
               3: "Inapetente", 
               4: "Comí forzado", 
               5: "Regular", 
               6: "Algo de Apetito", 
               7: "Bastante Apetito", 
               8: "Demasiado apetito", 
               9: "Mucho apetito", 
               10: "Muchisimo apetito"}

moodInter = {1: "Desganado", 
             2: "Desmotivado", 
             3: "Muy apático", 
             4: "Apático", 
             5: "Algo apático", 
             6: "Normal", 
             7: "Motivado", 
             8: "Muy motivado", 
             9: "Demasiado motivado", 
             10: "Eufórico"}

loadInter = {1: "Extrema", 
             2: "Fuertísima", 
             3: "Muy fuerte", 
             4: "Fuerte", 
             5: "Algo fuerte", 
             6: "Moderada", 
             7: "Ligera", 
             8: "Muy debíl", 
             9: "Demasiado débil", 
             10: "Inpercettible"}

ARCHIVO_JSON = "registro_calendario.json"

def cargar_datos():
    """Lee el archivo JSON. Si no existe, devuelve un diccionario vacío."""
    try:
        # Usamos encoding='utf-8' para que guarde bien los acentos
        with open(ARCHIVO_JSON, "r", encoding='utf-8') as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {} # Retorna un diccionario vacío si el archivo no existe aún

def guardar_datos(datos):
    """Guarda el diccionario de Python en el archivo JSON."""
    with open(ARCHIVO_JSON, "w", encoding='utf-8') as archivo:
        # indent=4 lo formatea bonito con espacios, ensure_ascii=False respeta los acentos
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def print_options():
        print(f"""
            -------- Sueño --------     -------- Apetito --------     -------- Ánimo --------     ---- Carga Muscular ---- 
            Noche en vela       - 1     Totalmente inapetente - 1     Desganado           - 1     Extrema              - 1
            Apenas dormí        - 2     Bastante inapetente   - 2     Desmotivado         - 2     Fuertísima           - 2
            Muy inquieto        - 3     Inapetente            - 3     Muy apático         - 3     Muy fuerte           - 3
            Inquieto            - 4     Comí forzado          - 4     Apático             - 4     Fuerte               - 4
            Desperte a veces    - 5     Regular               - 5     Algo apático        - 5     Algo fuerte          - 5
            Superficial         - 6     Algo de Apetito       - 6     Normal              - 6     Moderada             - 6
            Regular             - 7     Bastante Apetito      - 7     Motivado            - 7     Ligera               - 7
            Bueno               - 8     Demasiado apetito     - 8     Muy motivado        - 8     Muy debíl            - 8
            Profundo            - 9     Mucho apetito         - 9     Demasiado motivado  - 9     Demasiado débil      - 9
            Muy profundo        - 10    Muchisimo apetito     - 10    Eufórico            - 10    Inpercettible        - 10
            """)
        
def outRange(num, min, max):
    """Si se sale de rango lo mete al rango ya sea como valor máximo o minimo"""
    if num < min:
        num = min
    if num > max:
        num = max
    return num

def dataInput():
    """Pide los datos al usuario."""
    print("\n--- Ingreso de datos diarios ---")
    print_options()
    sleep = int(input("Ingresa tu nivel del sueño (1-10): "))
    hunger = int(input("Ingresa tu apetito (1-10): "))
    mood = int(input("Ingresa tu estado de animo (1-10): "))
    load = int(input("Ingresa tu percepcion de la carga (1-10): "))
    return outRange(sleep,1,10), outRange(hunger,1,10), outRange(mood,1,10), outRange(load,1,10)

def registrar_dia():
    """Junta la fecha con los datos y los guarda en el JSON."""
    calendario_datos = cargar_datos()
    
    fecha_input = input("\nIngresa la fecha (AAAA-MM-DD) o presiona Enter para hoy: ")
    if not fecha_input:
        fecha_input = datetime.date.today().strftime("%Y-%m-%d")
        
    s, h, m, l = dataInput()
    
    # 4. Guardamos el número (para tus futuras gráficas) y el texto (para que sea entendible)
    calendario_datos[fecha_input] = {
        "sueno": {
            "valor_numerico": s,
            "descripcion": sleepInter.get(s, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        },
        "apetito": {
            "valor_numerico": h,
            "descripcion": hungerInter.get(h, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        },
        "animo": {
            "valor_numerico": m,
            "descripcion": moodInter.get(m, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        },
        "carga": {
            "valor_numerico": l,
            "descripcion": loadInter.get(l, "Valor fuera de rango. Se tomo el valor mínimmo o máximo del rango")
        }
    }
    
    # 5. Guardamos en el archivo de texto JSON
    guardar_datos(calendario_datos)
    print(f"\n¡Datos del {fecha_input} guardados exitosamente!")

def generar_grafica():
    datos = cargar_datos()
    
    if not datos:
        return # Si no hay datos, no hacemos nada

    fechas = []
    sumas_totales = []

    # 1. Ordenamos las fechas cronológicamente
    fechas_ordenadas = sorted(datos.keys())

    # 2. Sumamos los valores de cada día
    for fecha in fechas_ordenadas:
        dia_data = datos[fecha]
        
        # Obtenemos los valores numéricos y los sumamos
        # Usamos .get("valor_numerico", 0) por si algún dato llega a faltar, asuma 0
        suma_dia = (
            dia_data["sueno"].get("valor_numerico", 0) +
            dia_data["apetito"].get("valor_numerico", 0) +
            dia_data["animo"].get("valor_numerico", 0) +
            dia_data["carga"].get("valor_numerico", 0)
        )
        
        # Guardamos la fecha para el eje X y la suma para el eje Y
        fechas.append(fecha)
        sumas_totales.append(suma_dia)

    # 3. Configuramos la gráfica (estilo similar al de tu imagen)
    plt.figure(figsize=(10, 5)) # Tamaño de la ventana
    
    # Dibujamos la línea con marcadores en cada punto
    # marker='o' pone los puntitos, linestyle='-' hace la línea continua
    plt.plot(fechas, sumas_totales, marker='o', linestyle='-', color='black', linewidth=1.5)

    # 4. Personalizamos los ejes y títulos
    plt.title('Representación Gráfica de Fatiga / Estado', fontsize=14, fontweight='bold')
    plt.xlabel('Días', fontsize=12)
    plt.ylabel('Suma (Puntuación Total)', fontsize=12)
    
    # Giramos las fechas del eje X para que no se amontonen si son muchos días
    plt.xticks(rotation=45)
    
    # Agregamos una cuadrícula de fondo igual a la de la imagen 1000031583.jpg
    plt.grid(True, linestyle='--', alpha=0.7) 
    
    # Ajustamos los márgenes para que no se corte nada
    plt.tight_layout()

    # 5. ¡Mostramos la gráfica en pantalla!
    plt.show()

def sim_reg_mes():
    for d in range(1,5):
        registrar_dia()


def main(args=None):
    #sim_reg_mes()
    generar_grafica()
    ##registrar_dia()
    ##print_options()

if __name__ == "__main__":
    main()