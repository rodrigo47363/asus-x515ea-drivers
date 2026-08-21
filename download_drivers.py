#!/usr/bin/env python3
import os
import sys
import json
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

DEST_DIR = "/home/rodrigo47363/ASUS_X515EA_Drivers"
HEADERS = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

CATEGORY_MAP = {
    "Chipset": "01_Chipset",
    "Graphics": "02_Graphics",
    "Audio": "03_Audio",
    "Networking": "04_Networking_WiFi_LAN",
    "Bluetooth": "05_Bluetooth",
    "Camera": "06_Camera",
    "Pointing Device": "07_Touchpad_PointingDevice",
    "Card Reader": "08_CardReader",
    "Biometric Authentication": "09_Biometrics_Fingerprint",
    "Utilidades": "10_Utilities",
    "BIOS": "11_BIOS_and_Firmware",
    "BIOS Update (Windows)": "11_BIOS_and_Firmware",
    "Firmware": "11_BIOS_and_Firmware"
}

def fetch_api_data():
    all_items = {}
    endpoints = [
        ('https://www.asus.com/support/webapi/ProductV2/GetPDDrivers?website=latin&model=x515ea&pdhashedid=&pdid=99999&cpu=X515EA&osid=52&siteID=www&sitelang=', 'Win11'),
        ('https://www.asus.com/support/webapi/ProductV2/GetPDDrivers?website=latin&model=x515ea&pdhashedid=&pdid=99999&cpu=X515EA&osid=45&siteID=www&sitelang=', 'Win10'),
        ('https://www.asus.com/support/webapi/ProductV2/GetPDBios?website=latin&model=x515ea&pdhashedid=&pdid=99999&cpu=X515EA&osid=52&siteID=www&sitelang=', 'BIOS_Win11'),
        ('https://www.asus.com/support/webapi/ProductV2/GetPDBios?website=latin&model=x515ea&pdhashedid=&pdid=99999&cpu=X515EA&osid=45&siteID=www&sitelang=', 'BIOS_Win10')
    ]

    for url, src in endpoints:
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                for cat in data.get('Result', {}).get('Obj', []):
                    cat_name = cat.get('Name')
                    for f in cat.get('Files', []):
                        dl_url = f.get('DownloadUrl', {}).get('Global') or f.get('DownloadUrl', {}).get('China') or ''
                        if dl_url and dl_url.startswith('/pub/'):
                            full_url = 'https://dlcdnets.asus.com' + dl_url
                            if full_url not in all_items:
                                size_str = f.get('FileSize', '0 MB').replace(' MB', '').replace(' KB', '').strip()
                                try:
                                    size_mb = float(size_str) if 'KB' not in f.get('FileSize', '') else float(size_str)/1024.0
                                except:
                                    size_mb = 0.0
                                all_items[full_url] = {
                                    'title': f.get('Title'),
                                    'version': f.get('Version'),
                                    'date': f.get('ReleaseDate'),
                                    'size': f.get('FileSize'),
                                    'size_mb': size_mb,
                                    'category': cat_name,
                                    'description': f.get('Description', ''),
                                    'filename': dl_url.split('/')[-1],
                                    'url': full_url
                                }
        except Exception as e:
            print(f"[WARN] Error fetching {url}: {e}", file=sys.stderr)

    # Filter to get latest version per component
    latest_drivers = {}
    for u, info in all_items.items():
        key = (info['category'], info['title'])
        if key not in latest_drivers or (info['date'] or '') > (latest_drivers[key]['date'] or ''):
            latest_drivers[key] = info

    return list(latest_drivers.values()), all_items

def download_file(item):
    cat_folder = CATEGORY_MAP.get(item['category'], '12_Other')
    target_dir = os.path.join(DEST_DIR, cat_folder)
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, item['filename'])

    url = item['url']
    if os.path.exists(target_path):
        current_size = os.path.getsize(target_path)
        if current_size > 1024:
            return f"[EXISTS] {item['filename']} ({current_size / (1024*1024):.2f} MB)"

    temp_path = target_path + ".tmp"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=120) as resp, open(temp_path, 'wb') as out_f:
                while True:
                    chunk = resp.read(128 * 1024)
                    if not chunk:
                        break
                    out_f.write(chunk)
            os.rename(temp_path, target_path)
            downloaded_mb = os.path.getsize(target_path) / (1024*1024)
            return f"[DOWNLOADED] [{item['category']}] {item['filename']} ({downloaded_mb:.2f} MB)"
        except Exception as e:
            if os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except:
                    pass
            if attempt == 2:
                return f"[ERROR] Failed {item['filename']} from {url}: {e}"

def generate_catalog_md(items):
    lines = [
        "# Controladores Oficiales ASUS X515EA",
        "",
        "Este catálogo contiene la lista de controladores y utilidades oficiales descargados para el modelo **ASUS X515EA** (compatibles con Windows 11 de 64 bits y Windows 10 de 64 bits).",
        "",
        "## Orden Recomendado de Instalación",
        "1. **Chipset**: Instalar los controladores de Chipset primero (`01_Chipset`), especialmente Intel Chipset Driver, Intel CSME, Serial IO (I2C, GPIO, SPI, UART) y DTT.",
        "2. **Gráficos**: Instalar el controlador Intel Graphics Driver (`02_Graphics`).",
        "3. **Audio**: Instalar el controlador Realtek Audio y componentes DTS / Intel ISST (`03_Audio`).",
        "4. **Red (Wi-Fi y Ethernet)**: Instalar el controlador correspondiente al chip de red de su equipo (`04_Networking_WiFi_LAN`).",
        "5. **Bluetooth**: Instalar el controlador Bluetooth correspondiente a la tarjeta inalámbrica instalada (`05_Bluetooth`).",
        "6. **Cámara y Lector de Tarjetas**: Instalar los controladores de Cámara (`06_Camera`) y Card Reader (`08_CardReader`).",
        "7. **Touchpad / Teclado numérico**: Instalar ASUS Precision Touchpad y NumberPad (`07_Touchpad_PointingDevice`).",
        "8. **Biometría**: Instalar el controlador de lector de huellas ELAN (`09_Biometrics_Fingerprint`).",
        "9. **Utilidades ASUS**: Instalar ASUS System Control Interface v3 y MyASUS Splendid (`10_Utilities`).",
        "10. **BIOS**: Actualización de BIOS (usar con precaución y conectado a la corriente) (`11_BIOS_and_Firmware`).",
        "",
        "---",
        "",
        "## Lista Detallada de Archivos Descargados",
        ""
    ]

    by_cat = {}
    for it in items:
        cat_folder = CATEGORY_MAP.get(it['category'], '12_Other')
        by_cat.setdefault((cat_folder, it['category']), []).append(it)

    for (folder, cat_name), cat_items in sorted(by_cat.items()):
        lines.append(f"### Carpeta `{folder}/` ({cat_name})")
        lines.append("")
        lines.append("| Componente | Versión | Fecha | Tamaño | Archivo |")
        lines.append("|---|---|---|---|---|")
        for it in sorted(cat_items, key=lambda x: x['title']):
            lines.append(f"| **{it['title']}** | `{it['version']}` | {it['date']} | {it['size']} | `{it['filename']}` |")
        lines.append("")

    return "\n".join(lines)

def main():
    print(f"Obteniendo lista de controladores desde ASUS API...")
    latest_items, all_items = fetch_api_data()
    print(f"Se encontraron {len(latest_items)} controladores principales más recientes ({len(all_items)} archivos históricos en total).")

    os.makedirs(DEST_DIR, exist_ok=True)

    print(f"Descargando {len(latest_items)} controladores a {DEST_DIR}...")
    with ThreadPoolExecutor(max_workers=6) as executor:
        futures = {executor.submit(download_file, item): item for item in latest_items}
        for future in as_completed(futures):
            res = future.result()
            print(res)

    catalog_path = os.path.join(DEST_DIR, "INSTRUCCIONES_Y_CATALOGO.md")
    with open(catalog_path, "w", encoding="utf-8") as f:
        f.write(generate_catalog_md(latest_items))

    print(f"\nProceso completado. Catálogo guardado en: {catalog_path}")

if __name__ == "__main__":
    main()
