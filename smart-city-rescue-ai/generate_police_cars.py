import sqlite3
import random

def generate_police_cars():
    conn = sqlite3.connect("rescue.db")
    c = conn.cursor()
    
    # Clear existing police cars
    c.execute("DELETE FROM police_cars")
    
    # Get all police stations
    c.execute("SELECT id, name, lat, lng FROM police_stations")
    stations = c.fetchall()
    
    generated_ids = []
    for station in stations:
        # User requested 6 cars per station
        num_cars = 6
        
        for i in range(num_cars):
            # Generate random offset. ~0.02 degrees is ~2km.
            lat_offset = random.uniform(-0.02, 0.02)
            lng_offset = random.uniform(-0.02, 0.02)
            
            lat = station[2] + lat_offset
            lng = station[3] + lng_offset
            
            # Extract simple prefix for the PCR ID (e.g. INFO for Infocity)
            name_parts = station[1].split()
            prefix = name_parts[0][:4].upper()
            car_id = f"{prefix}-PCR-{len(generated_ids) + 1:03d}"
            
            c.execute("INSERT INTO police_cars (id, lat, lng) VALUES (?, ?, ?)", (car_id, lat, lng))
            generated_ids.append(car_id)
            
    conn.commit()
    conn.close()
    print(f"Successfully generated {len(generated_ids)} dynamic PCR vans across {len(stations)} police stations.")

if __name__ == "__main__":
    generate_police_cars()
