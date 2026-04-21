import csv
from sqlmodel import Session
from schema import Product, engine

def extract_data(file_path: str):
    """Extrae datos desde un archivo CSV."""
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        return list(reader)

def transform_data(raw_data: list):
    """Transforma los datos (normalizar nombres, convertir precios a float, categorías en minúsculas)."""
    transformed = []
    for item in raw_data:
        try:
            # Normalizar nombre (Capitalizado)
            name = item['name'].strip().title()
            # Convertir precio a float
            price = float(item['price'])
            # Categoría en minúsculas
            category = item['category'].strip().lower()
            # Stock a int
            stock = int(item['stock'])
            
            product = Product(
                name=name,
                price=price,
                category=category,
                stock=stock
            )
            transformed.append(product)
        except (ValueError, KeyError) as e:
            print(f"Error transformando item {item}: {e}")
            continue
    return transformed

def load_data(products: list):
    """Carga los datos en la base de datos."""
    with Session(engine) as session:
        for product in products:
            # Evitar duplicados simples (opcional, pero buena práctica)
            session.add(product)
        session.commit()
    print(f"Se cargaron {len(products)} productos exitosamente.")

def run_etl(file_path: str):
    print("Iniciando ETL...")
    raw_data = extract_data(file_path)
    transformed_data = transform_data(raw_data)
    load_data(transformed_data)
    print("ETL finalizado.")

if __name__ == "__main__":
    run_etl("data/products.csv")
