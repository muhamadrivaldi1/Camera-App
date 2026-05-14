# IoT Camera Application

Aplikasi kamera sederhana berbasis Python dan OpenCV untuk IoT & Embedded System.

---

## Deskripsi

Aplikasi ini dapat digunakan untuk:

- Menampilkan live preview kamera secara realtime
- Mengambil gambar menggunakan keyboard
- Melakukan burst capture
- Mengatur parameter kamera
- Menyimpan hasil capture secara otomatis

---

## Teknologi yang Digunakan

- Python 3.11
- OpenCV
- Webcam / Kamera Laptop

---

## Features

### 1. Live Camera Preview
Menampilkan tampilan kamera secara realtime menggunakan OpenCV GUI.

### 2. Image Capture
Mengambil dan menyimpan gambar menggunakan tombol keyboard.

### 3. Burst Capture
Mengambil gambar secara terus-menerus selama tombol SPACE ditekan.

### 4. Camera Configuration
Mendukung konfigurasi parameter kamera seperti:

- Resolution
- Brightness
- Contrast
- ISO
- Shutter Speed / Exposure

Catatan:
Beberapa webcam mungkin tidak mendukung pengaturan ISO atau shutter speed secara manual tergantung hardware dan driver.

### 5. Keyboard Mapping
Kontrol aplikasi menggunakan keyboard.

---

## Struktur Project

```text
camera_app/
│
├── captures/
│
├── main.py
│
├── config.py
│
├── requirements.txt
│
└── README.md
```

---

## Installation

Install dependency menggunakan perintah berikut:

```bash
pip install -r requirements.txt
```

---

## Menjalankan Aplikasi

```bash
py -3.11 main.py
```

---

## Key Mapping

| Tombol | Fungsi |
|---|---|
| c | Capture satu gambar |
| SPACE | Burst capture |
| q | Keluar aplikasi |

---

## Output Capture

Semua hasil gambar akan otomatis disimpan ke folder:

```text
captures/
```

Contoh hasil file:

```text
capture_20250515_101200.jpg
burst_20250515_101205_1.jpg
```

---

## Konfigurasi Kamera

Semua konfigurasi kamera dapat diubah pada file:

```text
config.py
```

Contoh konfigurasi:

```python
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

BRIGHTNESS = 128
CONTRAST = 128

ISO = 100
SHUTTER_SPEED = -6
```

---

## Cara Kerja Aplikasi

1. Program membuka kamera menggunakan OpenCV
2. Kamera membaca frame secara realtime
3. Frame ditampilkan pada GUI preview
4. Program membaca input keyboard
5. Jika tombol ditekan:
   - capture gambar
   - burst capture
   - keluar aplikasi
6. Resource kamera dilepas saat aplikasi ditutup

---

## Notes

- Aplikasi menggunakan OpenCV built-in GUI (`cv2.imshow`)
- Tidak semua webcam mendukung manual ISO atau exposure control
- Jika kamera tidak muncul, ubah:

```python
cv2.VideoCapture(0)
```

menjadi:

```python
cv2.VideoCapture(1)
```

---

## Author

MUHAMAD RIVALDI