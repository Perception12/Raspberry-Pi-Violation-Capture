# Raspberry Pi Violation Image Capture System

## Overview
This project is a Raspberry Pi-based system for capturing traffic violation images using IP cameras. It listens for triggers from an ESP32 (via UART), captures images from RTSP streams, saves them locally, and uploads them to Supabase Storage. Metadata is also logged in a Supabase database.

## Features
- Listens for beam-break events from ESP32 via UART
- Captures images from two IP cameras (RTSP streams)
- Saves images locally on the Raspberry Pi
- Uploads images to Supabase Storage
- Logs violation metadata (location, camera, image URL) in Supabase

## Hardware Requirements
- Raspberry Pi (with UART enabled)
- ESP32 (or similar microcontroller for beam-break detection)
- Two IP cameras with RTSP streaming

## Software Requirements
- Python 3.7+
- See `requirements.txt` for required Python libraries

## Setup
1. **Clone the repository**
2. **Install dependencies:**
	```bash
	pip install -r requirements.txt
	```
3. **Environment Variables:**
	- Create a `.env` file in the project directory with the following variables:
	  ```env
	  SUPABASE_URL=your_supabase_url
	  SUPABASE_KEY=your_supabase_key
	  CAM1_RTSP=rtsp://user:pass@ip_address:port/stream1
	  CAM2_RTSP=rtsp://user:pass@ip_address:port/stream2
	  ```
4. **Connect hardware:**
	- Ensure the ESP32 is connected to the Raspberry Pi UART pins.
	- Connect IP cameras to the same network as the Raspberry Pi.

## Usage
Run the main script:
```bash
python main.py
```
The system will listen for UART triggers and capture/upload images automatically.

## File Structure
- `main.py` — Main script for UART listening, image capture, and upload
- `supabase_api.py` — Handles Supabase Storage and database operations
- `requirements.txt` — Python dependencies
- `.env` — Environment variables (not included in repo)

## Notes
- Make sure the Raspberry Pi user has permission to access the serial port.
- Images are saved locally in `/home/tcs/violations` (can be changed in `main.py`).
- The plate number is currently hardcoded as a placeholder in the database insert.

## License
MIT License