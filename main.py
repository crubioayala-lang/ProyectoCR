# API Development - Main File
# Import specific libraries, frameworks and tools for API creation

# 1. FastAPI and HTTPException
from fastapi import FastAPI, HTTPException

# 2. HTMLResponse and JSONResponse
from fastapi.responses import HTMLResponse, JSONResponse

# 3. Pandas and NLTK
import pandas as pd
import nltk

# 4. word_tokenize
from nltk.tokenize import word_tokenize

# 5. wordnet
from nltk.corpus import wordnet

# Configure NLTK data path
nltk.data.path.append('C:/Users/USUARIO/AppData/Roaming/nltk_data')

# Download required NLTK data
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')
nltk.download('stopwords')

# Etapa 5: Inicialización de la API
app = FastAPI(
    title="mi aplicacion de peliculas",
    version="1.0.0",
    description="API para análisis y consulta de películas y series de Netflix",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Etapa 8: Interfaz de visualización del chatbot
@app.get("/", response_class=HTMLResponse)
async def root():
    """
    Endpoint raíz - Interfaz web del chatbot
    """
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Chatbot de Películas</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            
            .container {
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                width: 100%;
                max-width: 800px;
                height: 90vh;
                display: flex;
                flex-direction: column;
                overflow: hidden;
            }
            
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px 30px;
                text-align: center;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            }
            
            .header h1 {
                font-size: 28px;
                margin-bottom: 5px;
            }
            
            .header p {
                font-size: 14px;
                opacity: 0.9;
            }
            
            .chat-container {
                flex: 1;
                padding: 20px;
                overflow-y: auto;
                background: #f5f7fa;
            }
            
            .message {
                margin-bottom: 15px;
                display: flex;
                animation: fadeIn 0.3s ease-in;
            }
            
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(10px); }
                to { opacity: 1; transform: translateY(0); }
            }
            
            .message.user {
                justify-content: flex-end;
            }
            
            .message.bot {
                justify-content: flex-start;
            }
            
            .message-content {
                max-width: 70%;
                padding: 12px 18px;
                border-radius: 18px;
                word-wrap: break-word;
            }
            
            .message.user .message-content {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
            }
            
            .message.bot .message-content {
                background: white;
                color: #333;
                border: 1px solid #e0e0e0;
            }
            
            .message-label {
                font-size: 12px;
                font-weight: bold;
                margin-bottom: 5px;
            }
            
            .movie-result {
                background: white;
                border: 1px solid #e0e0e0;
                border-radius: 12px;
                padding: 15px;
                margin-top: 10px;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
            }
            
            .movie-title {
                font-weight: bold;
                color: #667eea;
                font-size: 16px;
                margin-bottom: 8px;
            }
            
            .movie-info {
                font-size: 13px;
                color: #666;
                margin: 5px 0;
            }
            
            .movie-score {
                display: inline-block;
                background: #667eea;
                color: white;
                padding: 4px 10px;
                border-radius: 12px;
                font-size: 12px;
                margin-top: 8px;
            }
            
            .input-container {
                padding: 20px;
                background: white;
                border-top: 1px solid #e0e0e0;
            }
            
            .input-wrapper {
                display: flex;
                gap: 10px;
            }
            
            .input-field {
                flex: 1;
                padding: 15px;
                border: 2px solid #e0e0e0;
                border-radius: 25px;
                font-size: 15px;
                outline: none;
                transition: all 0.3s;
            }
            
            .input-field:focus {
                border-color: #667eea;
            }
            
            .send-button {
                padding: 15px 30px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 25px;
                cursor: pointer;
                font-size: 15px;
                font-weight: bold;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            
            .send-button:hover {
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
            }
            
            .send-button:active {
                transform: translateY(0);
            }
            
            .loading {
                display: none;
                text-align: center;
                padding: 10px;
                color: #667eea;
            }
            
            .loading.show {
                display: block;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🎬 Chatbot de Películas</h1>
                <p>Descríbeme qué película estás buscando y te recomendaré opciones</p>
            </div>
            
            <div class="chat-container" id="chatContainer">
                <div class="message bot">
                    <div class="message-content">
                        <div class="message-label">Chatbot</div>
                        ¡Hola! 👋 Soy tu asistente de películas. Descríbeme qué tipo de película estás buscando y te sugeriré las mejores opciones disponibles. Por ejemplo: "películas de acción", "dramas románticos", "comedia familiar", etc.
                    </div>
                </div>
            </div>
            
            <div class="loading" id="loading">Buscando películas...</div>
            
            <div class="input-container">
                <div class="input-wrapper">
                    <input type="text" 
                           id="userInput" 
                           class="input-field" 
                           placeholder="Escribe tu solicitud aquí..."
                           autocomplete="off">
                    <button onclick="sendMessage()" class="send-button">Enviar</button>
                </div>
            </div>
        </div>
        
        <script>
            const chatContainer = document.getElementById('chatContainer');
            const userInput = document.getElementById('userInput');
            const loading = document.getElementById('loading');
            
            function addMessage(content, isUser, results = null) {
                const messageDiv = document.createElement('div');
                messageDiv.className = 'message ' + (isUser ? 'user' : 'bot');
                
                let innerHTML = '<div class="message-content">';
                innerHTML += '<div class="message-label">' + (isUser ? 'Tú' : 'Chatbot') + '</div>';
                
                if (isUser) {
                    innerHTML += content;
                } else {
                    innerHTML += content;
                    
                    if (results && results.length > 0) {
                        innerHTML += '<br><br><strong>Películas encontradas (' + results.length + '):</strong>';
                        
                        results.slice(0, 5).forEach(movie => {
                            innerHTML += '<div class="movie-result">';
                            innerHTML += '<div class="movie-title">🎬 ' + movie.datos.title + '</div>';
                            innerHTML += '<div class="movie-info"><strong>Tipo:</strong> ' + movie.datos.type + '</div>';
                            innerHTML += '<div class="movie-info"><strong>Año:</strong> ' + movie.datos.release_year + '</div>';
                            innerHTML += '<div class="movie-info"><strong>Categorías:</strong> ' + movie.datos.listed_in + '</div>';
                            innerHTML += '<div class="movie-score">Relevancia: ' + (movie.puntuacion * 100).toFixed(1) + '%</div>';
                            innerHTML += '</div>';
                        }
                        
                        if (results.length > 5) {
                            innerHTML += '<div style="margin-top: 10px; text-align: center; color: #667eea;">... y ' + (results.length - 5) + ' películas más</div>';
                        }
                    }
                }
                
                innerHTML += '</div>';
                messageDiv.innerHTML = innerHTML;
                
                chatContainer.appendChild(messageDiv);
                chatContainer.scrollTop = chatContainer.scrollHeight;
            }
            
            async function sendMessage() {
                const message = userInput.value.trim();
                
                if (!message) return;
                
                // Agregar mensaje del usuario
                addMessage(message, true);
                userInput.value = '';
                
                // Mostrar loading
                loading.classList.add('show');
                
                try {
                    console.log('Enviando solicitud:', message);
                    const response = await fetch(`/chatbot/buscar?descripcion=${encodeURIComponent(message)}`);
                    console.log('Respuesta recibida:', response.status);
                    
                    const data = await response.json();
                    console.log('Datos recibidos:', data);
                    
                    if (response.ok) {
                        let botMessage = `Encontré ${data.total_encontrado} película(s) relacionada(s) con: "${data.descripcion_busqueda}"`;
                        addMessage(botMessage, false, data.peliculas);
                    } else {
                        addMessage(`Lo siento, no encontré películas relacionadas con tu búsqueda. Intenta con otras palabras clave.`, false);
                    }
                } catch (error) {
                    console.error('Error:', error);
                    addMessage(`Error al procesar tu solicitud: ${error.message}. Por favor intenta de nuevo.`, false);
                } finally {
                    loading.classList.remove('show');
                }
            }
            
            userInput.addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    sendMessage();
                }
            });
            
            // Hacer la función globalmente accesible
            window.sendMessage = sendMessage;
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/health")
async def health_check():
    """
    Endpoint de verificación de salud de la API
    """
    return {
        "status": "healthy",
        "message": "La API está funcionando correctamente",
        "timestamp": pd.Timestamp.now().isoformat()
    }

# Etapa 6: Rutas de filtros
@app.get("/peliculas")
async def obtener_lista_peliculas():
    """
    Ruta para obtener la lista de todas las películas disponibles en el dataset
    """
    if netflix_df is None:
        raise HTTPException(status_code=500, detail="Dataset no disponible")
    
    # Convertir el DataFrame a formato JSON
    peliculas = netflix_df.to_dict(orient='records')
    
    return {
        "total": len(peliculas),
        "peliculas": peliculas
    }

@app.get("/peliculas/{show_id}")
async def obtener_pelicula_por_id(show_id: str):
    """
    Ruta para obtener una película específica según su ID
    """
    if netflix_df is None:
        raise HTTPException(status_code=500, detail="Dataset no disponible")
    
    # Buscar la película por ID
    pelicula = netflix_df[netflix_df['show_id'] == show_id]
    
    if pelicula.empty:
        raise HTTPException(
            status_code=404, 
            detail=f"Película con ID '{show_id}' no encontrada"
        )
    
    # Convertir a diccionario
    pelicula_dict = pelicula.to_dict(orient='records')[0]
    
    return {
        "pelicula": pelicula_dict
    }

@app.get("/peliculas/categoria/{categoria}")
async def obtener_peliculas_por_categoria(categoria: str):
    """
    Ruta para obtener lista de películas según la categoría solicitada por el usuario
    """
    if netflix_df is None:
        raise HTTPException(status_code=500, detail="Dataset no disponible")
    
    # Buscar películas que contengan la categoría en 'listed_in' (case insensitive)
    peliculas_filtradas = netflix_df[
        netflix_df['listed_in'].str.contains(categoria, case=False, na=False)
    ]
    
    if peliculas_filtradas.empty:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontraron películas en la categoría '{categoria}'"
        )
    
    # Convertir a formato JSON
    peliculas = peliculas_filtradas.to_dict(orient='records')
    
    return {
        "categoria": categoria,
        "total": len(peliculas),
        "peliculas": peliculas
    }

# Etapa 7: Ruta del chatbot - Filtro por descripción
@app.get("/chatbot/buscar")
async def buscar_peliculas_por_descripcion(descripcion: str):
    """
    Ruta para obtener lista de películas que concuerden con la descripción del usuario
    Utiliza NLTK para procesamiento de lenguaje natural
    """
    print(f"Recibida búsqueda: {descripcion}")
    
    if netflix_df is None:
        print("ERROR: Dataset no disponible")
        raise HTTPException(status_code=500, detail="Dataset no disponible")
    
    if not descripcion or descripcion.strip() == "":
        print("ERROR: Descripción vacía")
        raise HTTPException(
            status_code=400,
            detail="La descripción no puede estar vacía"
        )
    
    try:
        # Filtrar películas con descripción disponible
        peliculas_con_descripcion = netflix_df[netflix_df['description'].notna()].copy()
        print(f"Películas con descripción: {len(peliculas_con_descripcion)}")
        
        # Normalizar la búsqueda
        descripcion_lower = descripcion.lower()
        palabras_busqueda = descripcion_lower.split()
        
        print(f"Palabras de búsqueda: {palabras_busqueda}")
        
        # Calcular coincidencias de palabras usando búsqueda simple
        resultados = []
        
        for idx, row in peliculas_con_descripcion.iterrows():
            try:
                descripcion_pelicula = str(row['description']).lower()
                
                # Buscar coincidencias de palabras
                palabras_coincidentes = [palabra for palabra in palabras_busqueda if palabra in descripcion_pelicula]
                
                if len(palabras_coincidentes) > 0:
                    # Calcular puntuación de relevancia simple
                    puntuacion = len(palabras_coincidentes) / len(palabras_busqueda)
                    
                    resultados.append({
                        'puntuacion': round(puntuacion, 4),
                        'palabras_coincidentes': list(set(palabras_coincidentes)),
                        'datos': row.to_dict()
                    })
            except Exception as e:
                print(f"Error procesando fila {idx}: {e}")
                continue
        
        print(f"Resultados encontrados: {len(resultados)}")
        
        if not resultados:
            raise HTTPException(
                status_code=404,
                detail=f"No se encontraron películas que coincidan con: '{descripcion}'"
            )
        
        # Ordenar por puntuación (mayor a menor)
        resultados_ordenados = sorted(resultados, key=lambda x: x['puntuacion'], reverse=True)
        
        return {
            "descripcion_busqueda": descripcion,
            "total_encontrado": len(resultados_ordenados),
            "peliculas": resultados_ordenados
        }
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"ERROR en búsqueda: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Error al procesar la búsqueda: {str(e)}"
        )

# Etapa 4: Carga del dataset - Netflix Titles
def load_netflix_dataset():
    """
    Carga el dataset de Netflix desde el archivo CSV con solo las columnas necesarias
    """
    try:
        # Columnas específicas que necesitamos
        required_columns = ['show_id', 'title', 'type', 'release_year', 'listed_in', 'description']
        
        df = pd.read_csv('Data Set/netflix_titles.csv', usecols=required_columns)
        print(f"Dataset cargado exitosamente: {df.shape[0]} filas, {df.shape[1]} columnas")
        print(f"Columnas cargadas: {list(df.columns)}")
        return df
    except FileNotFoundError:
        print("Error: No se encontró el archivo netflix_titles.csv")
        return None
    except KeyError as e:
        print(f"Error: Columna no encontrada en el dataset: {e}")
        return None
    except Exception as e:
        print(f"Error al cargar el dataset: {e}")
        return None

def get_column_info(df):
    """
    Obtiene información detallada de cada columna
    """
    if df is None:
        return None
    
    column_info = {}
    for col in df.columns:
        column_info[col] = {
            'tipo': str(df[col].dtype),
            'valores_unicos': df[col].nunique(),
            'valores_nulos': df[col].isnull().sum(),
            'porcentaje_nulos': round((df[col].isnull().sum() / len(df)) * 100, 2)
        }
    
    return column_info

def analyze_release_year(df):
    """
    Analiza específicamente la columna release_year del dataset
    """
    if df is None:
        print("No hay dataset para analizar")
        return
    
    print("\n=== ANÁLISIS DE RELEASE_YEAR ===")
    
    if 'release_year' not in df.columns:
        print("La columna 'release_year' no está disponible en el dataset")
        return
    
    col = 'release_year'
    print(f"\n--- ANÁLISIS DE LA COLUMNA: {col} ---")
    
    # Información básica
    print(f"Tipo de dato: {df[col].dtype}")
    print(f"Valores únicos: {df[col].nunique()}")
    print(f"Valores nulos: {df[col].isnull().sum()}")
    print(f"Porcentaje de nulos: {round((df[col].isnull().sum() / len(df)) * 100, 2)}%")
    
    # Valores únicos (muestra los primeros 10)
    unique_values = df[col].dropna().unique()
    print(f"Primeros 10 valores únicos:")
    for i, val in enumerate(sorted(unique_values)[:10]):
        print(f"  {i+1}. {val}")
    
    if len(unique_values) > 10:
        print(f"  ... y {len(unique_values) - 10} valores más")
    
    # Análisis específico de release_year
    years = df[col].dropna()
    if len(years) > 0:
        print(f"\nAnálisis específico de 'release_year':")
        print(f"Año más antiguo: {years.min()}")
        print(f"Año más reciente: {years.max()}")
        print(f"Rango de años: {years.max() - years.min()} años")
        
        # Distribución por décadas
        decades = (years // 10) * 10
        decade_counts = decades.value_counts().sort_index()
        print(f"Distribución por décadas:")
        for decade, count in decade_counts.items():
            print(f"  {int(decade)}s: {count} registros")
        
        # Top 10 años con más contenido
        year_counts = years.value_counts().sort_values(ascending=False)
        print(f"\nTop 10 años con más contenido:")
        for i, (year, count) in enumerate(year_counts.head(10).items()):
            print(f"  {i+1}. {year}: {count} registros")
    
    # Estadísticas descriptivas
    print(f"\nEstadísticas descriptivas:")
    print(df[col].describe())
    
    print("-" * 50)

# Cargar el dataset al iniciar la aplicación
netflix_df = load_netflix_dataset()

if netflix_df is not None:
    column_info = get_column_info(netflix_df)
    print("\n=== INFORMACIÓN DETALLADA DE COLUMNAS ===")
    for col, info in column_info.items():
        print(f"\n{col}:")
        for key, value in info.items():
            print(f"  {key}: {value}")
    
    # Análisis específico de release_year
    analyze_release_year(netflix_df)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
