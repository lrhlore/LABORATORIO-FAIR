# =========================================================
# SCRIPT DE TRADUCCIÓN IN SILICO DE ADN A PROTEÍNA
# Asignatura: Bioinformática
# Principios FAIR - Reproducibilidad de análisis genómicos
# =========================================================

import os

# Tabla de codones estándar del código genético
TABLA_CODONES = {
    'ATA':'I', 'ATC':'I', 'ATT':'I', 'ATG':'M',
    'ACA':'T', 'ACC':'T', 'ACG':'T', 'ACT':'T',
    'AAC':'N', 'AAT':'N', 'AAA':'K', 'AAG':'K',
    'AGC':'S', 'AGT':'S', 'AGA':'R', 'AGG':'R',
    'CTA':'L', 'CTC':'L', 'CTG':'L', 'CTT':'L',
    'CCA':'P', 'CCC':'P', 'CCG':'P', 'CCT':'P',
    'CAC':'H', 'CAT':'H', 'CAA':'Q', 'CAG':'Q',
    'CGA':'R', 'CGC':'R', 'CGG':'R', 'CGT':'R',
    'GTA':'V', 'GTC':'V', 'GTG':'V', 'GTT':'V',
    'GCA':'A', 'GCC':'A', 'GCG':'A', 'GCT':'A',
    'GAC':'D', 'GAT':'D', 'GAA':'E', 'GAG':'E',
    'GGA':'G', 'GGC':'G', 'GGG':'G', 'GGT':'G',
    'TCA':'S', 'TCC':'S', 'TCG':'S', 'TCT':'S',
    'TTC':'F', 'TTT':'F', 'TTA':'L', 'TTG':'L',
    'TAC':'Y', 'TAT':'Y', 'TAA':'_', 'TAG':'_', 'TGA':'_'
}

def traducir_adn_a_proteina(secuencia_adn):
    """Convierte una cadena de nucleótidos (ADN) en aminoácidos (proteína)."""
    # Limpiar espacios y saltos de línea, convertir a mayúsculas
    secuencia_adn = secuencia_adn.upper().replace("\n", "").replace(" ", "").replace("\r", "")
    proteina = []
    
    # Leer en bloques de 3 nucleótidos (codones)
    for i in range(0, len(secuencia_adn) - 2, 3):
        codon = secuencia_adn[i:i+3]
        aminoacido = TABLA_CODONES.get(codon, "X")
        if aminoacido == "_":  # Codón de parada (STOP)
            break
        proteina.append(aminoacido)
        
    return "".join(proteina)

def cargar_y_procesar_fasta(ruta_fasta):
    """Lee un archivo FASTA omitiendo las líneas de encabezado (>)"""
    if not os.path.exists(ruta_fasta):
        raise FileNotFoundError(f"No se encontró el archivo en: {ruta_fasta}")
        
    with open(ruta_fasta, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()
        
    # Filtrar el encabezado que empieza con '>'
    secuencia_adn = "".join([linea.strip() for linea in lineas if not linea.startswith(">")])
    return secuencia_adn

if __name__ == "__main__":
    # ⚠️ REVISA ESTA LÍNEA: Escribe el nombre EXACTO de tu archivo FASTA que subiste
    # Ejemplo: si tu archivo se llama "secuencia_TP53.fasta", déjalo así:
    NOMBRE_ARCHIVO_FASTA = "secuencia_TP53.fasta" 
    
    # Ruta relativa para acceder a la carpeta de datos crudos
    ruta_al_fasta = os.path.join("..", "01_datos_crudos", NOMBRE_ARCHIVO_FASTA)
    
    try:
        print(f"Cargando archivo desde: 01_datos_crudos/{NOMBRE_ARCHIVO_FASTA}...")
        adn = cargar_y_procesar_fasta(ruta_al_fasta)
        
        print("\nTraduciendo secuencia de ADN a Proteína...")
        proteina = traducir_adn_a_proteina(adn)
        
        print("\n--- RESULTADO DE LA TRADUCCIÓN ---")
        print(f"Longitud de ADN: {len(adn)} bp")
        print(f"Longitud de Proteína: {len(proteina)} aa")
        print(f"Secuencia traducida (primeros 50 aa): {proteina[:50]}...")
        
    except Exception as e:
        print(f"\n❌ Error al procesar: {e}")
