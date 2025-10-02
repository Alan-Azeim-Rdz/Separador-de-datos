import json
import os
import re

def split_json_articles(input_file_path: str, output_directory: str):
    """
    Divide un archivo JSON con una clave 'articles' en archivos JSON separados, 
    usando el 'id' y el 'title' para los nombres de archivo.

    Args:
        input_file_path (str): C:/Users/Lux/Documents/iso/datos_listos_para_db
        output_directory (str): C:/Users/Lux/Documents/iso
    """
    if not os.path.exists(input_file_path):
        print(f"Error: El archivo de entrada no se encuentra en {input_file_path}")
        return

    # Crear el directorio de salida si no existe
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)
        print(f"Directorio de salida creado en: {output_directory}")

    try:
        with open(input_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        articles_list = data.get("articles")

        if not articles_list or not isinstance(articles_list, list):
            print("Error: El archivo JSON debe contener una lista de objetos bajo la clave 'articles'.")
            return

        print(f"Archivo '{input_file_path}' cargado. Se encontraron {len(articles_list)} artículos.")

        for article in articles_list:
            article_id = article.get("id")
            article_title = article.get("title", f"articulo_{article_id}")

            # Limpiar el título para usarlo como nombre de archivo
            safe_title = re.sub(r'[\s/\\:*?"<>|]', '_', article_title)
            output_file_name = f"{article_id}_{safe_title}.json"
            output_file_path = os.path.join(output_directory, output_file_name)

            with open(output_file_path, 'w', encoding='utf-8') as outfile:
                json.dump(article, outfile, indent=4, ensure_ascii=False)
            
            print(f"Artículo {article_id} guardado en '{output_file_path}'")

        print("\n¡Proceso de división completado con éxito! 🎉")

    except json.JSONDecodeError as e:
        print(f"Error al decodificar JSON: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

# --- Ejemplo de uso con tu archivo ---
if __name__ == "__main__":
    # Nombre del archivo de entrada que contiene los artículos
    input_file = "C:/Users/Lux/Documents/iso/datos_listos_para_db.json"
    # Nombre del directorio donde se guardarán las secciones
    output_folder = "articulos_divididos_con_titulo"
    
    split_json_articles(input_file, output_folder)