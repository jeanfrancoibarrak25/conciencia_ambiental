# 🌎 Test de Tipos de Conciencia Ambiental

Aplicación web en **Streamlit** que determina, mediante un test sencillo de 20 preguntas,
el **tipo de conciencia ambiental** de cada persona expresado en **porcentajes que suman 100 %**.

## Tipos evaluados
| Tipo | Idea central | Base teórica |
|---|---|---|
| 🌿 Ecocéntrica | Valora la naturaleza por sí misma | Thompson y Barton (1994); Naess (1973) |
| 🏙️ Antropocéntrica | Cuida el ambiente por el bienestar humano | Thompson y Barton (1994) |
| ⚙️ Tecnocéntrica | Confía en la ciencia y la tecnología | O'Riordan (1981) |
| 📣 Activa / Proactiva | Convierte la preocupación en acción colectiva | Stern (2000); Gomera (2008) |
| 😐 Apática / Indiferente | Poco interés o responsabilidad ambiental | Thompson y Barton (1994) |

## Funciones
- Test de 20 preguntas de elección única (orden de opciones mezclado para evitar sesgos).
- Cada respuesta vale 5 %; el resultado suma siempre 100 %.
- Gráficos: dona, barras, radar e indicador del **índice de compromiso ambiental** (100 % − % apático).
- Tipo dominante, perfil (marcado, predominante o mixto), características, fortalezas, aspectos a mejorar y recomendaciones.
- Página con la descripción de los 5 tipos y referencias.
- **Registro grupal**: acumula los resultados de varias personas, muestra el perfil promedio y permite descargar/cargar un CSV.
- Descarga del informe individual en **HTML** (con gráficos) y **CSV**.

## Estructura
```
conciencia-ambiental/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

## Ejecutar en tu computadora
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Subir a GitHub
1. Crea un repositorio nuevo en https://github.com/new (por ejemplo `conciencia-ambiental`), público.
2. Pulsa **Add file → Upload files** y arrastra todo el contenido de la carpeta
   (incluida la carpeta `.streamlit`). Si la web no deja subir la carpeta oculta, créala con
   **Add file → Create new file** y escribe como nombre `.streamlit/config.toml`, pegando su contenido.
3. Pulsa **Commit changes**.

O desde la terminal:
```bash
git init
git add .
git commit -m "Test de tipos de conciencia ambiental"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/conciencia-ambiental.git
git push -u origin main
```

## Publicar en Streamlit Community Cloud
1. Entra a https://share.streamlit.io e inicia sesión con tu cuenta de GitHub.
2. Pulsa **Create app → Deploy a public app from GitHub**.
3. Elige el repositorio `conciencia-ambiental`, rama `main` y archivo principal `app.py`.
4. (Opcional) Personaliza la URL, por ejemplo `conciencia-ambiental.streamlit.app`.
5. Pulsa **Deploy**. En unos minutos la app estará en línea.

## Nota
Test orientativo con fines educativos; no sustituye a un instrumento psicométrico validado.
El registro grupal se guarda solo durante la sesión: descarga el CSV antes de cerrar.
