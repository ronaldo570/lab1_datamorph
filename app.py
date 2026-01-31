import streamlit as st
import pandas as pd
import json

# Configuración de la página
st.set_page_config(layout="wide", page_title="DataMorph JSON")

st.title("DataMorph JSON: Traductor NoSQL")

# JSON de Ejemplo inicial (Prompt 1)
example_json = [
    {"id": 1, "nombre": "Ana", "edad": 28},
    {"id": 2, "nombre": "Beto", "ciudad": "Madrid"},
    {"id": 3, "nombre": "Carla", "habilidades": ["Python", "SQL"]}
]

# Dividir la pantalla en dos columnas (Prompt 1)
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Editor JSON (Entrada)")
    # Área de texto para pegar el JSON
    json_input = st.text_area(
        "Pega tu lista de objetos JSON aquí:", 
        value=json.dumps(example_json, indent=2),
        height=400
    )

with col2:
    st.subheader("2. Visor Tabular (Salida)")
    
    # Bloque Try-Except para manejo de errores (Prompt 3)
    try:
        # Convertir el texto a objeto Python
        data = json.loads(json_input)
        
        # Normalizar JSON a DataFrame de Pandas (Prompt 1)
        df = pd.json_normalize(data)
        
        # Mostrar la tabla
        st.dataframe(df, use_container_width=True)
        
        # --- Sección de Analítica de Esquema (Prompt 2) ---
        st.divider()
        st.subheader("Analítica del Esquema")
        
        # Listar columnas detectadas
        st.write(f"**Columnas detectadas:** {list(df.columns)}")
        
        # Contar valores nulos
        total_nulls = df.isnull().sum().sum()
        st.metric(label="Total de Valores Nulos (NaN)", value=total_nulls)
        
        # Advertencia sobre eficiencia (Prompt 2)
        if total_nulls > 0:
            st.warning(
                "⚠️ Advertencia: Se han detectado valores nulos. "
                "En SQL esto sería ineficiente (espacio desperdiciado), "
                "pero en NoSQL es normal y se conoce como 'Sparse Data'."
            )
            
    except json.JSONDecodeError:
        st.error("Error de Formato: El texto introducido no es un JSON válido. Revisa las comas y comillas.")
    except Exception as e:
        st.error(f"Ocurrió un error inesperado: {e}")

# Expander con explicación teórica (Prompt 3)
with st.expander("📚 Teoría: Esquema Fijo (SQL) vs Esquema Flexible (NoSQL)"):
    st.markdown("""
    * **SQL (Esquema Fijo):** Funciona como una 'cárcel'. Si no defines la columna antes, no puedes guardar el dato. Es rígido y requiere migraciones para cambios ("Schema-on-Write").
    * **NoSQL (Esquema Dinámico):** Es flexible. Si aparece un dato nuevo (ej. 'puntos_fidelidad'), se guarda sin afectar a los demás registros. La estructura se decide al leer ("Schema-on-Read").
    """)