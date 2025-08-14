import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
import pandas as pd
from dotenv import load_dotenv

from services.text_extraction import extract_text_from_pdf, extract_text_from_txt
from providers.openai_provider import analyze_with_openai
from providers.gemini_provider import analyze_with_gemini

load_dotenv()

# Sekarang dukung CSV, PDF, TXT
ALLOWED_EXTENSIONS = {'.csv', '.pdf', '.txt'}

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET_KEY', 'dev-secret')
    app.config['UPLOAD_FOLDER'] = os.environ.get('UPLOAD_FOLDER', 'uploads')
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    @app.route('/', methods=['GET', 'POST'])
    def index():
        uploaded = False
        if request.method == 'POST':
            file = request.files.get('csv_file')
            if file and file.filename.endswith('.csv'):
                save_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(file.filename))
                file.save(save_path)
                df = pd.read_csv(save_path)
                uploaded = True
            else:
                flash('Format file harus CSV.', 'danger')
                return redirect(url_for('index'))
        else:
            csv_path = os.path.join(os.path.dirname(__file__), 'data', 'sample_economy.csv')
            df = pd.read_csv(csv_path)

        # Pastikan urut tanggal
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')

        labels = df['date'].dt.strftime('%Y-%m-%d').tolist()
        series = {
            'cpi': df['cpi'].round(2).tolist(),
            'gdp_growth': df['gdp_growth'].round(2).tolist(),
            'unemployment_rate': df['unemployment_rate'].round(2).tolist(),
        }

        return render_template('index.html', labels=labels, series=series, uploaded=uploaded)

    @app.route('/analyze', methods=['GET', 'POST'])
    def analyze():
        if request.method == 'GET':
            return render_template('analyze.html', result=None, raw_text=None)

        provider = request.form.get('provider', 'openai')
        model = request.form.get('model', 'DEFAULT')
        prompt_goal = request.form.get('goal', 'Ringkasan 3–5 kalimat')
        text_input = request.form.get('text_input', '').strip()
        uploaded_file = request.files.get('file')

        extracted_text = ""
        if uploaded_file and uploaded_file.filename:
            filename = secure_filename(uploaded_file.filename)
            ext = os.path.splitext(filename)[1].lower()
            if ext not in ALLOWED_EXTENSIONS:
                flash(f'Format file {ext} tidak didukung. Gunakan CSV, PDF, atau TXT.', 'danger')
                return redirect(url_for('analyze'))
            
            save_path = os.path.join(
                app.config['UPLOAD_FOLDER'],
                f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{filename}"
            )
            uploaded_file.save(save_path)

            try:
                if ext == '.pdf':
                    extracted_text = extract_text_from_pdf(save_path)
                elif ext == '.txt':
                    extracted_text = extract_text_from_txt(save_path)
                elif ext == '.csv':
                    df = pd.read_csv(save_path)
                    extracted_text = (
                        "DATASET PREVIEW:\n" +
                        df.head().to_csv(index=False) +
                        "\n\nSTATISTIK:\n" +
                        df.describe(include='all').to_string()
                    )
            except Exception as e:
                flash(f'Gagal memproses file: {e}', 'danger')
                return redirect(url_for('analyze'))

        raw_text = extracted_text if extracted_text else text_input
        if not raw_text:
            flash('Masukkan teks atau unggah file terlebih dahulu.', 'warning')
            return redirect(url_for('analyze'))

        system_instruction = (
            "Anda adalah analis keuangan/ekonomi yang teliti. "
            "Buat ringkasan terstruktur, soroti metrik kunci (pertumbuhan, margin, likuiditas), "
            "risiko & katalis, serta sentimen. Berikan bullet-point dan tabel Markdown bila relevan."
        )
        user_prompt = (
            f"TUJUAN: {prompt_goal}\n"
            f"TEKS SUMBER:\n{raw_text[:20000]}"
        )

        try:
            if provider == 'openai':
                try:
                    result = analyze_with_openai(user_prompt, system_instruction, model)
                except Exception:
                    result = analyze_with_gemini(user_prompt, system_instruction, model)
            elif provider == 'gemini':
                result = analyze_with_gemini(user_prompt, system_instruction, model)
            else:
                result = 'Provider tidak dikenal.'
        except Exception as e:
            result = f'Gagal memanggil API: {e}'

        return render_template('analyze.html', result=result, raw_text=raw_text[:2000])

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
