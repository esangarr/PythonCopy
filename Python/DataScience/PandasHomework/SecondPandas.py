    import pandas as pd
    import matplotlib.pyplot as plt

    # ==========================================
    # Parte 1: Carga y primera revisión
    # ==========================================
    # Cargar el archivo CSV en un DataFrame llamado df
    df = pd.read_csv('soccer_players.csv')

    # Mostrar las primeras 5 filas
    print("--- Primeras 5 filas ---")
    print(df.head())

    # Revisar las dimensiones (filas y columnas)
    print("\n--- Dimensiones (filas, columnas) ---")
    print(df.shape)

    # Revisar tipos de datos y valores no nulos
    print("\n--- Información general (df.info) ---")
    df.info()

    # Estadísticas descriptivas básicas
    print("\n--- Estadísticas descriptivas ---")
    print(df.describe())
    print(f"Edad promedio de los jugadores: {df['age'].mean():.2f}")


    # ==========================================
    # Parte 2: Manejo de tipos de datos
    # ==========================================
    # Limpiar signos '$' y comas ',' de market_value y convertir a numérico (float)
    df['market_value'] = (
        df['market_value']
        .astype(str)
        .str.replace('$', '', regex=False)
        .str.replace(',', '', regex=False)
    )
    df['market_value'] = pd.to_numeric(df['market_value'], errors='coerce')

    # Convertir contract_end_date a formato de fecha (datetime)
    df['contract_end_date'] = pd.to_datetime(df['contract_end_date'], errors='coerce')

    # Asegurar que la columna goals sea numérica
    df['goals'] = pd.to_numeric(df['goals'], errors='coerce')

    # Confirmar los nuevos tipos de datos
    print("\n--- Tipos de datos actualizados ---")
    print(df.dtypes)


    # ==========================================
    # Parte 3: Manejo de datos faltantes (NaN)
    # ==========================================
    # Contar valores nulos por columna antes de limpiar
    print("\n--- Valores faltantes (antes) ---")
    print(df.isna().sum())

    # Eliminar filas donde 'rating' esté vacío
    df.dropna(subset=['rating'], inplace=True)

    # Rellenar 'market_value' y 'age' con el promedio de cada columna
    df['market_value'] = df['market_value'].fillna(df['market_value'].mean())
    df['age'] = df['age'].fillna(df['age'].mean())

    # Rellenar 'goals' faltantes con 0
    df['goals'] = df['goals'].fillna(0)

    # Verificar que ya no queden valores faltantes en las columnas limpiadas
    print("\n--- Valores faltantes (después) ---")
    print(df.isna().sum())


    # ==========================================
    # Parte 4: Análisis Exploratorio de Datos (EDA)
    # ==========================================
    # Revisar y eliminar filas duplicadas si existen
    duplicados = df.duplicated().sum()
    print(f"\nFilas duplicadas encontradas: {duplicados}")
    if duplicados > 0:
        df.drop_duplicates(inplace=True)

    # Filtrar jugadores con más de 10 goles
    top_scorers = df[df['goals'] > 10]
    print("\n--- Goleadores con más de 10 goles ---")
    print(top_scorers[['team', 'age', 'goals']].head())

    # Agrupar por equipo para obtener el total de goles
    goles_por_equipo = df.groupby('team')['goals'].sum().sort_values(ascending=False)
    print("\n--- Total de goles por equipo ---")
    print(goles_por_equipo)
    print(f"\nEquipo con más goles: {goles_por_equipo.idxmax()} ({goles_por_equipo.max():.0f} goles)")


    # ==========================================
    # Parte 5: Visualización con Matplotlib
    # ==========================================
    # 1. Histograma de edades
    plt.figure(figsize=(8, 5))
    plt.hist(df['age'], bins=15, color='skyblue', edgecolor='black')
    plt.title('Age Distribution of Players')
    plt.xlabel('Age')
    plt.ylabel('Number of Players')
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.show()

    # 2. Gráfica de barras: Total de goles por equipo
    plt.figure(figsize=(10, 5))
    goles_por_equipo.plot(kind='bar', color='green', edgecolor='black')
    plt.title('Total Goals by Team')
    plt.xlabel('Team')
    plt.ylabel('Total Goals')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()

    # 3. Gráfica de dispersión: Edad vs. Goles
    plt.figure(figsize=(8, 5))
    plt.scatter(df['age'], df['goals'], color='coral', s=60, alpha=0.7, edgecolors='black')
    plt.title('Player Age vs. Goals Scored')
    plt.xlabel('Age')
    plt.ylabel('Goals')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()