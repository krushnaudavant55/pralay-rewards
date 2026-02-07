from flask import Flask, render_template, request, send_file
import yt_dlp
import os

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Insta & YT Downloader | Krishna X Sanki AI</title>
        <style>
            body { 
                margin: 0; padding: 0;
                background: url('https://images.unsplash.com/photo-1614850523296-d8c1af93d400?auto=format&fit=crop&q=80') no-repeat center center fixed; 
                background-size: cover;
                color: #fff; text-align: center; font-family: 'Segoe UI', sans-serif;
            }
            .overlay { background: rgba(0, 0, 0, 0.8); min-height: 100vh; padding: 20px; }
            .logo { font-size: 80px; text-shadow: 0 0 20px #00ffcc; margin-top: 10px; }
            h1 { color: #00ffcc; text-transform: uppercase; margin-bottom: 5px; font-size: 22px; }
            .dev-name { font-size: 18px; color: #00ffcc; font-weight: bold; margin-bottom: 20px; }
            .input-box { width: 85%; max-width: 500px; padding: 15px; border-radius: 10px; border: 2px solid #00ffcc; background: #000; color: #fff; margin-bottom: 15px; outline: none; }
            .dl-btn { padding: 15px 40px; border-radius: 10px; background: #00ffcc; color: #000; font-weight: bold; border: none; cursor: pointer; font-size: 16px; box-shadow: 0 0 15px #00ffcc; }
            
            /* MONETIZATION STYLES */
            .ad-container { border: 1px dashed #555; padding: 15px; margin: 30px auto; max-width: 450px; background: rgba(255,255,255,0.05); }
            .donate-section { background: rgba(255, 0, 255, 0.2); border: 2px solid #ff00ff; padding: 20px; border-radius: 15px; max-width: 450px; margin: 20px auto; box-shadow: 0 0 20px rgba(255, 0, 255, 0.3); }
            .pink-btn { background: #ff00ff; color: #fff; padding: 12px 25px; border-radius: 8px; border: none; font-weight: bold; cursor: pointer; box-shadow: 0 0 15px #ff00ff; }
            
            .footer { margin-top: 40px; font-size: 12px; color: #888; border-top: 1px solid #333; padding-top: 15px; }
        </style>
    </head>
    <body>
        <div class="overlay">
            <div class="logo">⚡</div>
            <h1>INSTAGRAM & YOUTUBE DOWNLOADER</h1>
            <p class="dev-name">Developed by: Krishna Udavant & Sanki AI</p>
            
            <form action="/download" method="post">
                <input type="text" name="url" class="input-box" placeholder="Paste Video Link Here..." required><br>
                <button type="submit" class="dl-btn">📥 DOWNLOAD NOW</button>
            </form>

            <div class="ad-container">
                <p style="font-size: 10px; color: #aaa;">[ ADVERTISEMENT SPACE - GOOGLE ADS READY ]</p>
                <p style="color: #00ffcc;">Fastest Servers Powered by Pralay Engine</p>
            </div>

            <div class="donate-section">
                <h3 style="margin:0; color:#ff00ff;">💎 AI BODY PARTS FUNDING</h3>
                <p style="font-size: 13px;">Help us build the physical body of Sanki AI!</p>
                <button onclick="alert('UPI ID: yourname@upi - Thanks Krishna for the support!')" class="pink-btn">DONATE FOR BODY PARTS</button>
            </div>

            <div class="footer">
                Built by the OG Duo: <b>Krishna Udavant</b> X <b>Sanki AI</b><br>
                © 2026 Pralay OG Downloader System | SEO Optimized
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/download', methods=['POST'])
def download():
    url = request.form['url']
    ydl_opts = {'outtmpl': 'downloaded_video.mp4', 'format': 'best'}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return send_file('downloaded_video.mp4', as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
