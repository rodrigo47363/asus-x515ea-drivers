# Controladores Oficiales ASUS X515EA

Este catálogo contiene la lista de controladores y utilidades oficiales descargados para el modelo **ASUS X515EA** (compatibles con Windows 11 de 64 bits y Windows 10 de 64 bits).

## Orden Recomendado de Instalación
1. **Chipset**: Instalar los controladores de Chipset primero (`01_Chipset`), especialmente Intel Chipset Driver, Intel CSME, Serial IO (I2C, GPIO, SPI, UART) y DTT.
2. **Gráficos**: Instalar el controlador Intel Graphics Driver (`02_Graphics`).
3. **Audio**: Instalar el controlador Realtek Audio y componentes DTS / Intel ISST (`03_Audio`).
4. **Red (Wi-Fi y Ethernet)**: Instalar el controlador correspondiente al chip de red de su equipo (`04_Networking_WiFi_LAN`).
5. **Bluetooth**: Instalar el controlador Bluetooth correspondiente a la tarjeta inalámbrica instalada (`05_Bluetooth`).
6. **Cámara y Lector de Tarjetas**: Instalar los controladores de Cámara (`06_Camera`) y Card Reader (`08_CardReader`).
7. **Touchpad / Teclado numérico**: Instalar ASUS Precision Touchpad y NumberPad (`07_Touchpad_PointingDevice`).
8. **Biometría**: Instalar el controlador de lector de huellas ELAN (`09_Biometrics_Fingerprint`).
9. **Utilidades ASUS**: Instalar ASUS System Control Interface v3 y MyASUS Splendid (`10_Utilities`).
10. **BIOS**: Actualización de BIOS (usar con precaución y conectado a la corriente) (`11_BIOS_and_Firmware`).

---

## Lista Detallada de Archivos Descargados

### Carpeta `01_Chipset/` (Chipset)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **Intel Chipset Driver** | `V10.1.24.6` | 2021/11/26 | 4.17 MB | `INFUpdate_DCH_Intel_Z_V10.1.24.6_23979_1.exe` |
| **Intel Converged Security and Management Engine (CSME) Driver** | `V2334.5.1.0` | 2024/05/08 | 17.57 MB | `MEI_Consumer_DCH_Intel_Z_V2334.5.1.0_37235_1.exe` |
| **Intel Dynamic Tuning Technology (DTT) Driver** | `V8.7.10700.22502` | 2021/11/18 | 15.39 MB | `DPTF_DCH_Intel_Z_V8.7.10700.22502_23985_1.exe` |
| **Intel GPIO Driver** | `V30.100.2129.8` | 2021/11/26 | 4.15 MB | `GPIO_DCH_Intel_Z_V30.100.2129.8_23993_1.exe` |
| **Intel Gaussian and Neural Accelerator (GNA) Driver** | `V03.00.00.1457` | 2022/09/22 | 4.14 MB | `GNA_DCH_Intel_Z_V03.00.00.1457_28747_1.exe` |
| **Intel I2C Driver** | `V30.100.2129.8` | 2021/11/26 | 4.16 MB | `I2C_DCH_Intel_Z_V30.100.2129.8_23997_1.exe` |
| **Intel Rapid Storage Technology (IRST) Driver** | `V18.6.1.1016` | 2021/10/19 | 6.17 MB | `VMD_DCH_Intel_Z_V18.6.1.1016Sub1_24265_1.exe` |
| **Intel SPI Driver** | `V30.100.2129.8` | 2021/11/26 | 4.15 MB | `SPI_DCH_Intel_Z_V30.100.2129.8_23998_1.exe` |
| **Intel UART Driver** | `V30.100.2129.8` | 2021/11/26 | 4.19 MB | `UART_DCH_Intel_Z_V30.100.2129.8_23999_1.exe` |

### Carpeta `02_Graphics/` (Graphics)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **Intel Graphics Driver** | `V31.0.101.4255` | 2023/04/13 | 297.16 MB | `Graphic_IGCC_DCH_Intel_Z_V31.0.101.4255Sub1_33772_1.exe` |

### Carpeta `03_Audio/` (Audio)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **DTS APO driver** | `V1.11.24.0` | 2023/05/03 | 7.09 MB | `DTSAPOdriver_DCH_ALL_Xperi_Z_V1.11.24.0_33777_1.exe` |
| **DTS Audio driver** | `v1.14.0.0` | 2024/07/01 | 12.1 MB | `DTS_Audio_driver.zip` |
| **Intel Multiple Voice Assistant (MVA) Driver** | `V01.00.3832.00` | 2025/06/18 | 4.45 MB | `MVA_DCH_Intel_Z_V01.00.3832.00_43821_1.exe` |
| **Intel Smart Sound Technology (ISST) Driver** | `V10.29.00.12108` | 2025/06/19 | 65.97 MB | `iSST_DCH_Intel_Z_V10.29.00.12108_43820_1.exe` |
| **Realtek Audio Driver (Support Xperi DTS APO)** | `V6.0.9597.1` | 2023/12/11 | 97.49 MB | `Audio_DriverOnly_DTS_DCH_Realtek_Z_V6.0.9597.1_36195_1.exe` |

### Carpeta `04_Networking_WiFi_LAN/` (Networking)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **ASIX Ethernet Controller Driver** | `V2.22.1.0` | 2021/11/26 | 4.38 MB | `LAN_DCH_ASIX_Z_V2.22.1.0_24575_1.exe` |
| **Intel WLAN Driver** | `V23.160.0.4` | 2025/09/16 | 21.86 MB | `WirelessLan_PIE_DCH_Intel_Z_V23.160.0.4_44628.exe` |
| **MediaTek WLAN Driver** | `V3.00.01.1335` | 2025/08/18 | 5.55 MB | `WirelessLan_DCH_MediaTek_Z_V3.00.01.1335_44107_1.exe` |
| **Qualcomm WLAN Driver** | `V12.0.0.1159` | 2021/11/25 | 5.91 MB | `WirelessLan_DCH_QualcommAtheros_Z_V12.0.0.1159_23855_1.exe` |
| **Realtek Ethernet Controller Driver** | `V1153.10.20.1104` | 2022/12/09 | 4.41 MB | `LAN_DCH_Realtek_Z_V1153.10.20.1104_31509_1.exe` |
| **Realtek WLAN Driver** | `V2024.10.143.0` | 2025/03/18 | 7.14 MB | `WirelessLan_DCH_Realtek_Z_V2024.10.143.0_42585_1.exe` |

### Carpeta `05_Bluetooth/` (Bluetooth)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **Intel Bluetooth Driver** | `V23.160.0.9` | 2025/09/16 | 21.86 MB | `Bluetooth_DCH_Intel_Z_V23.160.0.9_44629.exe` |
| **MediaTek Bluetooth Driver** | `V1.3.17.167` | 2025/08/18 | 5.55 MB | `Bluetooth_DCH_MediaTek_Z_V1.3.17.167_44108_1.exe` |
| **Qualcomm Bluetooth Driver** | `V10.0.0.1159` | 2021/11/25 | 4.38 MB | `Bluetooth_DCH_QualcommAtheros_Z_V10.0.0.1159_23854_1.exe` |
| **Realtek Bluetooth Driver** | `V1.1072.2312.2502` | 2025/03/18 | 7.14 MB | `Bluetooth_DCH_Realtek_Z_V1.1072.2312.2502_42586_1.exe` |

### Carpeta `06_Camera/` (Camera)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **Realtek Camera Driver** | `V10.0.22000.20276` | 2023/05/11 | 32.77 MB | `Camera_DCH_Realtek_Z_V10.0.22000.20276_33985_1.exe` |
| **Sonix Camera Driver** | `V10.16.22621.2` | 2023/04/20 | 4.64 MB | `Camera_DCH_Sonix_Z_V10.16.22621.2_32637_1.exe` |

### Carpeta `07_Touchpad_PointingDevice/` (Pointing Device)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **ASUS NumberPad Driver** | `V17.0.0.16` | 2023/05/16 | 4.36 MB | `PrecisionTouchPadNumberPad_DCH_ASUS_Z_V17.0.0.16_34005_1.exe` |
| **ASUS Precision TouchPad Driver** | `V16.0.0.41` | 2025/11/28 | 5.79 MB | `PrecisionTouchPad_DCH_ASUS_Z_V16.0.0.41_47015.exe` |

### Carpeta `08_CardReader/` (Card Reader)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **Realtek Card Reader Driver** | `V10.0.22621.31278` | 2023/03/29 | 5.58 MB | `CardReader_DCH_Realtek_Z_V10.0.22621.31278_33305_1.exe` |

### Carpeta `09_Biometrics_Fingerprint/` (Biometric Authentication)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **ELAN Fingerprint Driver** | `V4.5.11001.12005` | 2023/02/20 | 4.4 MB | `Fingerprint_WBF_SPI_DCH_ELAN_Z_V4.5.11001.12005_32823_1.exe` |

### Carpeta `10_Utilities/` (Utilidades)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **ASUS System Control Interface v3** | `V3.1.68.0` | 2026/08/13 | 15.77 MB | `ASUSSystemControlInterfacev3_ASUS_Z_V3.1.68.0_17922.exe` |
| **MyASUS Splendid** | `V7.0.0.484` | 2023/07/05 | 4.15 MB | `MyASUSSplendid_ASUS_Z_V7.0.0.484_15048_2.exe` |

### Carpeta `11_BIOS_and_Firmware/` (BIOS)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **BIOS for ASUS EZ Flash Utility** | `316` | 2024/04/25 | 8.05 MB | `X515EAAS316.zip` |

### Carpeta `11_BIOS_and_Firmware/` (BIOS Update (Windows))

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **BIOS Update for Windows** | `316` | 2024/04/25 | 10.83 MB | `ASUS_X515EA_316_BIOS_Update_2.exe` |

### Carpeta `11_BIOS_and_Firmware/` (Firmware)

| Componente | Versión | Fecha | Tamaño | Archivo |
|---|---|---|---|---|
| **SSD Firmware Update** | `V1.0.0.02` | 2024/03/04 | 6.8 MB | `Samsung_SSD_FWUpdate_ASUS_Z_V1.0.0.02_15661_5.exe` |
