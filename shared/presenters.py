from shared.interfaces import IHtmlPresenter

class WebHtmlPresenter(IHtmlPresenter):
    def render(self) -> str:
        return """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>UDLA - Arquitectura de Software</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #080c14;
            --card-bg: rgba(255, 255, 255, 0.02);
            --card-border: rgba(255, 255, 255, 0.06);
            --text-color: #f3f4f6;
            --text-muted: #9ca3af;
            --accent-primary: #ec4899;
            --accent-secondary: #8b5cf6;
            --accent-glow: rgba(139, 92, 246, 0.3);
            --success: #10b981;
            --error: #ef4444;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Outfit', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow-x: hidden;
            position: relative;
        }

        /* Ambient background glow */
        body::before {
            content: '';
            position: absolute;
            width: 400px;
            height: 400px;
            background: radial-gradient(circle, var(--accent-secondary) 0%, transparent 70%);
            top: -10%;
            left: -10%;
            opacity: 0.15;
            pointer-events: none;
            z-index: 0;
        }

        body::after {
            content: '';
            position: absolute;
            width: 450px;
            height: 450px;
            background: radial-gradient(circle, var(--accent-primary) 0%, transparent 70%);
            bottom: -10%;
            right: -10%;
            opacity: 0.12;
            pointer-events: none;
            z-index: 0;
        }

        .container {
            width: 100%;
            max-width: 500px;
            padding: 20px;
            z-index: 10;
        }

        .card {
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 28px;
            padding: 40px;
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            box-shadow: 0 30px 60px rgba(0, 0, 0, 0.4);
            transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
        }

        .card:hover {
            border-color: rgba(139, 92, 246, 0.2);
            box-shadow: 0 30px 60px rgba(139, 92, 246, 0.05);
        }

        .header {
            text-align: center;
            margin-bottom: 36px;
        }

        .header h1 {
            font-size: 2.2rem;
            font-weight: 800;
            background: linear-gradient(135deg, #ffffff 40%, var(--accent-secondary) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
            letter-spacing: -0.02em;
        }

        .header p {
            color: var(--text-muted);
            font-size: 0.95rem;
            font-weight: 300;
        }

        .form-group {
            margin-bottom: 28px;
        }

        .form-group label {
            display: block;
            margin-bottom: 10px;
            font-size: 0.8rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--text-muted);
        }

        .input-control {
            width: 100%;
            padding: 16px 20px;
            background: rgba(255, 255, 255, 0.01);
            border: 1px solid var(--card-border);
            border-radius: 14px;
            color: var(--text-color);
            font-family: inherit;
            font-size: 1rem;
            outline: none;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
        }

        .input-control:focus {
            border-color: var(--accent-secondary);
            background: rgba(255, 255, 255, 0.04);
            box-shadow: 0 0 20px var(--accent-glow);
        }

        .btn-submit {
            width: 100%;
            padding: 16px;
            border: none;
            border-radius: 14px;
            font-family: inherit;
            font-size: 1rem;
            font-weight: 600;
            color: white;
            background: linear-gradient(135deg, var(--accent-secondary) 0%, var(--accent-primary) 100%);
            cursor: pointer;
            position: relative;
            overflow: hidden;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            box-shadow: 0 4px 15px rgba(139, 92, 246, 0.15);
        }

        .btn-submit:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(139, 92, 246, 0.3);
        }

        .btn-submit:active {
            transform: translateY(0);
        }

        .btn-submit .spinner {
            display: none;
            width: 20px;
            height: 20px;
            border: 2px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 0.8s linear infinite;
            position: absolute;
            left: 50%;
            top: 50%;
            margin-left: -10px;
            margin-top: -10px;
        }

        .btn-submit.loading {
            color: transparent;
            pointer-events: none;
        }

        .btn-submit.loading .spinner {
            display: block;
        }

        .result-container {
            margin-top: 36px;
            display: none;
            animation: fadeIn 0.4s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        .result-title {
            font-size: 0.8rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--text-muted);
            margin-bottom: 10px;
        }

        .result-box {
            background: rgba(0, 0, 0, 0.2);
            border: 1px solid var(--card-border);
            border-radius: 14px;
            padding: 20px;
            font-family: 'Courier New', Courier, monospace;
            font-size: 0.9rem;
            color: #38bdf8;
            word-break: break-all;
            white-space: pre-wrap;
        }

        .result-box.success {
            border-color: rgba(16, 185, 129, 0.25);
            background: rgba(16, 185, 129, 0.02);
        }

        .result-box.error {
            border-color: rgba(239, 68, 68, 0.25);
            background: rgba(239, 68, 68, 0.02);
            color: #f87171;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .footer {
            text-align: center;
            margin-top: 28px;
            font-size: 0.8rem;
            color: var(--text-muted);
            opacity: 0.6;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <div class="header">
                <h1>Servidor Serverless</h1>
                <p>Diseño y Arquitectura de Software</p>
            </div>
            
            <div class="form-group">
                <label for="nameInput">Nombre a enviar (msj)</label>
                <input type="text" id="nameInput" class="input-control" placeholder="Ej. Ana" autocomplete="off" required>
            </div>

            <button id="sendBtn" class="btn-submit" onclick="fetchGreeting()">
                <span>Enviar Petición</span>
                <div class="spinner"></div>
            </button>

            <div id="resultContainer" class="result-container">
                <div class="result-title">Respuesta JSON Recibida</div>
                <pre id="resultBox" class="result-box"></pre>
            </div>
        </div>
        <div class="footer">
            Universidad de Las Américas &copy; 2026
        </div>
    </div>

    <script>
        document.getElementById('nameInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                fetchGreeting();
            }
        });

        async function fetchGreeting() {
            const inputVal = document.getElementById('nameInput').value.trim();
            const btn = document.getElementById('sendBtn');
            const resultContainer = document.getElementById('resultContainer');
            const resultBox = document.getElementById('resultBox');

            if (!inputVal) {
                alert('Por favor ingrese un nombre.');
                return;
            }

            btn.classList.add('loading');
            resultContainer.style.display = 'none';

            try {
                const response = await fetch(`/api/hello?msj=${encodeURIComponent(inputVal)}`);
                const data = await response.json();
                
                resultBox.textContent = JSON.stringify(data, null, 4);
                
                if (response.ok) {
                    resultBox.className = 'result-box success';
                } else {
                    resultBox.className = 'result-box error';
                }
            } catch (err) {
                resultBox.textContent = JSON.stringify({ error: "Error de red", details: err.message }, null, 4);
                resultBox.className = 'result-box error';
            } finally {
                btn.classList.remove('loading');
                resultContainer.style.display = 'block';
            }
        }
    </script>
</body>
</html>
"""
