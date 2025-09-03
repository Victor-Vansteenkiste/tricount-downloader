# Tricount Transaction Downloader

This tool allows you to fetch all transactions and attachments from a shared Tricount and save them in a structured and user-friendly format. It includes both a command-line interface and a user-friendly web interface built with Streamlit.

## Features
- 🌐 **Web Interface**: Easy-to-use Streamlit web app for downloading transactions
- 📊 **Multiple Export Formats**: Save transactions to Excel, CSV, or Sesterce-compatible CSV
- 📎 **Attachment Download**: Download all attachments and organize them in a folder
- 🔍 **Transaction Preview**: View transaction summary and preview before downloading
- ⚡ **Real-time Processing**: Fetch and download transactions with live progress feedback

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/MrNachoX/tricount-downloader.git
   cd tricount-downloader
   ```
2. Create and activate virtual environment named venv (optional):
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Web Interface (Recommended) 🌐

The easiest way to use this tool is through the web interface:

1. **Start the web app**:
   ```bash
   python run_app.py
   ```
   Or manually:
   ```bash
   streamlit run streamlit_app.py
   ```

2. **Open your browser** to `http://localhost:8501`

3. **Enter your Tricount key** and click "Fetch & Download Transactions"

4. **Download the CSV** file automatically generated for you

#### Finding Your Tricount Key
1. Open your Tricount in a web browser
2. Look at the URL - it should look like: `https://tricount.com/en/.../YOUR_KEY`
3. Copy the key part (usually a string of letters and numbers)

**Example:** If your URL is `https://tricount.com/en/settle/tFrrWPNGNiWjIXZstz`, then your key is `tFrrWPNGNiWjIXZstz`

### Option 2: Command Line Interface 💻

For advanced users or automation:

1. **Edit the script**: Replace the placeholder `tricount_key` in `main.py` with your actual Tricount key

2. **Customize exports** (optional):
   - Uncomment `handler.write_to_sesterce_csv(...)` for Sesterce-compatible export
   - Uncomment `handler.download_attachments(...)` to download receipt images

3. **Run the script**:
   ```bash
   python main.py
   ```

### Outputs
- **CSV File**: `Transactions {Tricount Title}.csv` with all transaction data
- **Excel File**: `Transactions {Tricount Title}.xlsx` (command-line only)
- **Attachments Folder**: `Attachments {Tricount Title}/` with all receipt images (command-line only)
- **Sesterce CSV**: Specially formatted for Sesterce import (command-line only)
