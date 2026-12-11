# Smart Supermarket Sales Management System

## 1. Project Folder Structure
```
smart-supermarket-system/
├── frontend/
│   ├── index.html          # Complete single-page prototype (all 7 modules)
│   └── css/style.css       # Custom print & animation styles
├── backend/
│   ├── app.py              # Flask REST API server
│   ├── ai_forecast.py      # Pandas + Scikit-learn RandomForest sales forecasting
│   └── requirements.txt    # Python dependencies
├── database/
│   └── schema.sql          # MySQL relational schema (users, products, customers, invoices)
└── README.md
```

## 2. How to Run Locally
- **Frontend Prototype Only:** Open `frontend/index.html` directly in any modern browser (demo login: `admin` / `admin123`).
- **With Python Flask + AI Backend:**
  1. `cd backend && pip install -r requirements.txt`
  2. `python app.py` (starts API on `http://localhost:5000`)
  3. Import `database/schema.sql` into MySQL Workbench or CLI (`mysql -u root -p < database/schema.sql`).

## 3. How to Deploy Online
- **Frontend:** Push `frontend/` to GitHub and deploy free on **Vercel**, **Netlify**, or **GitHub Pages**.
- **Backend + AI:** Deploy `backend/` on **Render** or **Railway** (`gunicorn app:app`) and connect to a managed MySQL database (PlanetScale / Railway MySQL / Aiven).

## 4. Future Scope: Converting to an Android Application
1. **Capacitor / WebView Wrapper:** Wrap `frontend/` with **Ionic Capacitor** (`npx cap add android`) to compile a native `.apk`/`.aab` with minimal code changes.
2. **Native Camera Barcode Scanning:** Integrate `@capacitor-mlkit/barcode-scanning` so staff can scan product EAN-13 barcodes directly into the POS cart using the phone camera.
3. **Bluetooth Thermal Receipt Printing:** Connect 58mm/80mm portable ESC/POS thermal printers via Bluetooth for instant GST bill printing.
4. **Offline-First Sync:** Use SQLite/IndexedDB on Android to continue billing during internet outages and sync with the cloud MySQL server once online.
